#!/usr/bin/env python3
"""Extract objective audio features from reference zouk tracks.

Usage:
    python tools/analyze.py zouk-training-set analysis-results/features

For each audio file it writes <name>.json with: tags, duration, tempo, key,
loudness (LUFS), spectral balance, rhythm fingerprint (16th-note grid of kick /
hi-hat onsets) and a coarse section map (energy per 8 bars). These numbers are
the raw material for the Suno prompts in analysis-results/; they are measured,
not "heard", so treat style words in the prompts as interpretation of them.
"""
import json
import subprocess
import sys
from pathlib import Path

import librosa
import numpy as np

SR = 22050
AUDIO_EXT = {".mp3", ".wav", ".flac", ".m4a", ".aiff", ".ogg"}

# Krumhansl-Schmuckler key profiles
MAJOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
MINOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def ffprobe_tags(path):
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(path)],
        capture_output=True, text=True,
    ).stdout
    fmt = json.loads(out or "{}").get("format", {})
    tags = {k.lower(): v for k, v in fmt.get("tags", {}).items()
            if k.lower() in {"title", "artist", "album", "genre", "date", "comment", "bpm", "tkey", "initialkey"}}
    return tags, float(fmt.get("bit_rate", 0)) / 1000


def lufs(path):
    res = subprocess.run(
        ["ffmpeg", "-nostats", "-i", str(path), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    summary = res[res.rfind("Summary:"):]
    vals = {}
    for line in summary.splitlines():
        line = line.strip()
        for key, label in (("I:", "integrated_lufs"), ("LRA:", "loudness_range_lu"), ("Peak:", "true_peak_dbfs")):
            if line.startswith(key):
                try:
                    vals[label] = float(line.split()[1])
                except (IndexError, ValueError):
                    pass
    return vals


def detect_key(y_harm):
    chroma = librosa.feature.chroma_cqt(y=y_harm, sr=SR).mean(axis=1)
    best = None
    for i in range(12):
        for mode, prof in (("major", MAJOR), ("minor", MINOR)):
            r = np.corrcoef(np.roll(prof, i), chroma)[0, 1]
            if best is None or r > best[0]:
                best = (r, f"{NOTES[i]} {mode}")
    return best[1], round(float(best[0]), 3)


def band_onset_env(S, freqs, lo, hi):
    band = S[(freqs >= lo) & (freqs < hi)]
    env = np.maximum(0, np.diff(librosa.amplitude_to_db(band + 1e-10), axis=1)).mean(axis=0)
    return np.concatenate([[0], env])


def rhythm_grid(env, beat_frames, steps_per_beat=4, beats_per_bar=4):
    """Average onset strength on a 16-step bar grid, rotated so the strongest kick step is step 1."""
    grid = []
    for b0, b1 in zip(beat_frames[:-1], beat_frames[1:]):
        pos = np.linspace(b0, b1, steps_per_beat, endpoint=False).astype(int)
        grid.append(env[np.clip(pos, 0, len(env) - 1)])
    grid = np.array(grid)
    n_bars = len(grid) // beats_per_bar
    if n_bars == 0:
        return np.zeros(steps_per_beat * beats_per_bar)
    bars = grid[: n_bars * beats_per_bar].reshape(n_bars, -1)
    return bars.mean(axis=0)


def to_pattern(vec, rot):
    v = np.roll(vec, -rot)
    v = v / (v.max() + 1e-9)
    return "".join("X" if x > 0.66 else "x" if x > 0.4 else "." for x in v), [round(float(x), 2) for x in v]


def analyze(path):
    y, _ = librosa.load(str(path), sr=SR, mono=True)
    dur = len(y) / SR
    y_harm, y_perc = librosa.effects.hpss(y)

    tempo, beats = librosa.beat.beat_track(y=y_perc, sr=SR, start_bpm=90)
    tempo = float(np.atleast_1d(tempo)[0])
    beat_times = librosa.frames_to_time(beats, sr=SR)

    key, key_conf = detect_key(y_harm)

    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512))
    freqs = librosa.fft_frequencies(sr=SR, n_fft=2048)
    power = (S ** 2).sum(axis=1)
    bands = {"sub_20_60": (20, 60), "bass_60_250": (60, 250), "lowmid_250_2k": (250, 2000),
             "presence_2k_6k": (2000, 6000), "air_6k_11k": (6000, 11025)}
    total = power.sum()
    band_ratio = {k: round(float(power[(freqs >= lo) & (freqs < hi)].sum() / total), 4) for k, (lo, hi) in bands.items()}

    centroid = float(librosa.feature.spectral_centroid(S=S, sr=SR).mean())
    harm_e, perc_e = float((y_harm ** 2).sum()), float((y_perc ** 2).sum())
    onset_rate = len(librosa.onset.onset_detect(y=y, sr=SR)) / dur

    kick_env = band_onset_env(S, freqs, 30, 150)
    snare_env = band_onset_env(S, freqs, 150, 2500)
    hat_env = band_onset_env(S, freqs, 6000, 11025)
    kick_vec = rhythm_grid(kick_env, beats)
    rot = int(np.argmax(kick_vec))
    kick_pat, kick_vals = to_pattern(kick_vec, rot)
    snare_pat, snare_vals = to_pattern(rhythm_grid(snare_env, beats), rot)
    hat_pat, hat_vals = to_pattern(rhythm_grid(hat_env, beats), rot)

    # Section map: RMS + low-end + brightness per 8-bar block (32 beats)
    rms = librosa.feature.rms(y=y, hop_length=512)[0]
    low = S[freqs < 150].sum(axis=0)
    cent = librosa.feature.spectral_centroid(S=S, sr=SR)[0]
    block = 32
    edges = list(beats[::block]) + [len(rms) - 1]
    sections = []
    peak_rms = rms.max() + 1e-9
    peak_low = low.max() + 1e-9
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a < 10:
            continue
        e = float(rms[a:b].mean() / peak_rms)
        sections.append({
            "start": round(float(librosa.frames_to_time(a, sr=SR)), 1),
            "end": round(float(librosa.frames_to_time(b, sr=SR)), 1),
            "energy": round(e, 2),
            "low_end": round(float(low[a:b].mean() / peak_low), 2),
            "brightness_hz": int(cent[a:b].mean()),
        })
    if sections:
        es = np.array([s["energy"] for s in sections])
        hi_t, lo_t = np.percentile(es, 70), np.percentile(es, 30)
        for s in sections:
            s["level"] = "HIGH" if s["energy"] >= hi_t else "LOW" if s["energy"] <= lo_t else "MID"

    tags, kbps = ffprobe_tags(path)
    return {
        "file": path.name,
        "style_folder": path.parent.name,
        "tags": tags,
        "bitrate_kbps": round(kbps),
        "duration_s": round(dur, 1),
        "tempo_bpm": round(tempo, 1),
        "tempo_note": "librosa estimate; zouk usually sits 75-95 BPM, so a value near 150-190 means double-time detection",
        "key": key,
        "key_confidence": key_conf,
        "loudness": lufs(path),
        "spectral_centroid_hz": int(centroid),
        "band_energy_ratio": band_ratio,
        "harmonic_to_percussive": round(harm_e / (perc_e + 1e-9), 2),
        "onsets_per_second": round(onset_rate, 2),
        "rhythm_16th_grid": {
            "legend": "16 steps = 1 bar of 4/4, rotated so strongest kick = step 1; X strong, x medium, . weak",
            "kick": kick_pat, "snare_clap_mid": snare_pat, "hihat_shaker": hat_pat,
            "kick_values": kick_vals, "snare_values": snare_vals, "hat_values": hat_vals,
        },
        "sections_8bar": sections,
    }


def main():
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "zouk-training-set")
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "analysis-results/features")
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in src.rglob("*") if p.suffix.lower() in AUDIO_EXT)
    for p in files:
        target = out / (p.stem + ".json")
        print(f"analyzing {p.name} ...", flush=True)
        try:
            data = analyze(p)
        except Exception as exc:  # keep going on a bad file
            print(f"  FAILED: {exc}")
            continue
        target.write_text(json.dumps(data, indent=2, ensure_ascii=False))
        print(f"  {data['tempo_bpm']} BPM, {data['key']}, {data['loudness'].get('integrated_lufs')} LUFS, kick {data['rhythm_16th_grid']['kick']}")


if __name__ == "__main__":
    main()
