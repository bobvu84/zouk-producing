#!/usr/bin/env python3
"""Generate a Bob Vu zouk backing-track skeleton as a multi-track MIDI file.

No dependencies (pure Python). Drag the .mid into GarageBand / Logic / Ableton.

    python3 tools/make_midi.py --mood bright --bpm 75 --out midi/trong-com-bright-75bpm.mid
    python3 tools/make_midi.py --mood dark   --bpm 72 --out midi/trong-com-dark-72bpm.mid
    python3 tools/make_midi.py --mood bright --style heavy --out midi/trong-com-heavy-75bpm.mid
    python3 tools/make_midi.py --mood bright --transpose 2   # move everything up 2 semitones (C -> D)

Tracks:
  1 Zouk Drums      GM drums (ch 10): kick, rim 3-3-2, shaker 16ths  -> GarageBand: set to a Drum Kit
  2 Trong Com Perc  GM congas (ch 10) as a stand-in for trống cơm     -> replace with a real sample later
  3 Bass            root / drone bass following the kick
  4 Pentatonic Pad  sus / add9 / 6 / m7 chords that stay inside C major pentatonic (C D E G A)
  5 Markers         section names (Intro, Verse, Drop, ...)

The tempo rule is 72-76 BPM (dance-floor safe zone); 78-82 only as an occasional peak; >82 refused.
The drum pattern is a starting point to adjust by ear, not a transcription of any reference track.
"""
import argparse
import struct
from pathlib import Path

PPQ = 480
STEP = PPQ // 4  # one 16th note
BAR = STEP * 16

# GM drum notes
KICK, RIM, CLAP, SHAKER, CLOSED_HAT = 36, 37, 39, 82, 42
LOW_CONGA, OPEN_HI_CONGA, MUTE_HI_CONGA, LOW_TOM = 64, 63, 62, 45

# Chords: every note is inside C major pentatonic (C D E G A) = A minor pentatonic
C4 = 60
CHORDS = {
    "Cadd9": [48, 55, 62, 64],   # C G D E
    "C6":    [48, 55, 64, 69],   # C G E A
    "Am7":   [45, 52, 60, 67],   # A E C G
    "Dsus4": [50, 57, 62, 67],   # D A D G
    "Gsus2": [43, 50, 57, 62],   # G D A D
    "Asus4": [45, 52, 62, 64],   # A E D E
    "A5":    [45, 52, 57, 64],   # open fifths A E A E
    "C5":    [48, 55, 60, 67],   # open fifths C G C G
}
ROOT = {"Cadd9": 36, "C6": 36, "Am7": 33, "Dsus4": 38, "Gsus2": 31, "Asus4": 33, "A5": 33, "C5": 36}

PROGRESSIONS = {
    "bright": ["Cadd9", "Am7", "Dsus4", "Gsus2"],
    "dark": ["Am7", "Am7", "Gsus2", "Asus4"],
}
OPEN_FIFTH = {"bright": "C5", "dark": "A5"}

# Arrangement: (section, bars, layers)
# layers: k=kick, r=rim, s=shaker, t=trong com perc, b=bass, p=pad, f=open-fifths pad (used when no p)
ARRANGEMENT = [
    ("Intro - trong com solo", 4, "t"),
    ("Intro - open fifths, no bass", 4, "tf"),
    ("Verse", 16, "krstbp"),
    ("Build - tremolo / rim only", 4, "rstp"),
    ("Drop", 16, "krstbp"),
    ("Breakdown - bass out (dan bau solo here)", 8, "fp"),
    ("Build", 4, "rstp"),
    ("Drop", 16, "krstbp"),
    ("Outro - DJ mix out", 8, "tsf"),
]

# 16-step patterns (1 = step 1). Velocity per hit.
RIM_PAT = {4: 92, 7: 84, 12: 92, 15: 84}          # 3-3-2 "chi-chi" on each half bar
SHAKER_PAT = {i: (70 if i % 2 == 1 else 46) for i in range(1, 17)}
TRONG_COM_PAT = [(1, LOW_CONGA, 100), (6, OPEN_HI_CONGA, 88), (8, MUTE_HI_CONGA, 70),
                 (9, LOW_CONGA, 92), (11, MUTE_HI_CONGA, 70), (14, OPEN_HI_CONGA, 88)]
# (step, length in steps, vel)
BASS_PATTERNS = {
    "clean": [(1, 6, 104), (7, 2, 80), (9, 6, 98), (15, 2, 76)],   # short plucked bass
    "heavy": [(1, 8, 124), (9, 6, 118), (15, 2, 96)],               # Auler-style sustained 808 sub
}
KICK_VEL = {"clean": {1: 112, 9: 100, 15: 64}, "heavy": {1: 127, 9: 120, 15: 82}}
BASS_PROGRAM = {"clean": 33, "heavy": 38}  # GM fingered bass / synth bass 1


def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append(0x80 | (n & 0x7F))
        n >>= 7
    return bytes(reversed(out))


class Track:
    def __init__(self, name):
        self.events = []  # (tick, order, bytes)
        self.meta(0, 0x03, name.encode())

    def meta(self, tick, kind, data):
        self.events.append((tick, 0, b"\xff" + bytes([kind]) + vlq(len(data)) + data))

    def program(self, tick, ch, prog):
        self.events.append((tick, 1, bytes([0xC0 | ch, prog])))

    def note(self, tick, ch, pitch, vel, length):
        pitch = max(0, min(127, pitch))
        self.events.append((tick, 2, bytes([0x90 | ch, pitch, vel])))
        self.events.append((tick + length, 1, bytes([0x80 | ch, pitch, 0])))

    def encode(self):
        body, last = b"", 0
        for tick, _, data in sorted(self.events, key=lambda e: (e[0], e[1])):
            body += vlq(tick - last) + data
            last = tick
        body += b"\x00\xff\x2f\x00"
        return b"MTrk" + struct.pack(">I", len(body)) + body


def build(mood, bpm, transpose, style="clean"):
    drums, perc, bass, pad, markers = (Track("Zouk Drums"), Track("Trong Com Perc (stand-in)"),
                                       Track("Bass"), Track("Pentatonic Pad"), Track("Markers"))
    markers.meta(0, 0x51, struct.pack(">I", round(60_000_000 / bpm))[1:])
    markers.meta(0, 0x58, bytes([4, 2, 24, 8]))
    bass.program(0, 0, BASS_PROGRAM[style])
    pad.program(0, 1, 89)    # warm pad
    prog = PROGRESSIONS[mood]
    bar_index = 0
    for section, n_bars, layers in ARRANGEMENT:
        start = bar_index * BAR
        markers.meta(start, 0x06, section.encode())
        for b in range(n_bars):
            t0 = (bar_index + b) * BAR
            chord = prog[(bar_index + b) % len(prog)]
            fill = (b % 4 == 3) and "k" in layers and b == n_bars - 1
            if "k" in layers:
                for step, vel in KICK_VEL[style].items():
                    drums.note(t0 + (step - 1) * STEP, 9, KICK, vel, STEP)
            if "r" in layers:
                for step, vel in RIM_PAT.items():
                    drums.note(t0 + (step - 1) * STEP, 9, RIM, vel, STEP)
                if section.startswith("Build"):  # build: rim doubles on 8ths in the last 2 bars
                    if b >= n_bars - 2:
                        for step in range(1, 17, 2):
                            drums.note(t0 + (step - 1) * STEP, 9, CLAP, 60 + step * 3, STEP)
            if "s" in layers:
                for step, vel in SHAKER_PAT.items():
                    drums.note(t0 + (step - 1) * STEP, 9, SHAKER, vel, STEP)
            if fill:
                for step, vel in ((13, 80), (14, 86), (15, 92), (16, 100)):
                    drums.note(t0 + (step - 1) * STEP, 9, LOW_TOM, vel, STEP)
            if "t" in layers:
                for step, pitch, vel in TRONG_COM_PAT:
                    perc.note(t0 + (step - 1) * STEP, 9, pitch, vel, STEP)
            if "b" in layers:
                root = ROOT[chord] + transpose
                for step, length, vel in BASS_PATTERNS[style]:
                    bass.note(t0 + (step - 1) * STEP, 0, root, vel, length * STEP - 10)
            if "p" in layers:
                for pitch in CHORDS[chord]:
                    pad.note(t0, 1, pitch + transpose, 72, BAR - 20)
            if "f" in layers and "p" not in layers:
                for pitch in CHORDS[OPEN_FIFTH[mood]]:
                    pad.note(t0, 1, pitch + transpose, 64, BAR - 20)
        bar_index += n_bars
    tracks = [markers, drums, perc, bass, pad]
    header = b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), PPQ)
    return header + b"".join(t.encode() for t in tracks), bar_index


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mood", choices=sorted(PROGRESSIONS), default="bright")
    ap.add_argument("--bpm", type=float, default=None, help="default: 75 bright / 72 dark")
    ap.add_argument("--style", choices=sorted(BASS_PATTERNS), default="clean",
                    help="clean = short bass; heavy = Auler-style sustained 808 sub + harder kick")
    ap.add_argument("--transpose", type=int, default=0, help="semitones, to match the vocal key")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    bpm = a.bpm or (75 if a.mood == "bright" else 72)
    if bpm > 82:
        ap.error("tempo above 82 BPM is outside the zouk dance-floor range (safe zone 72-76)")
    if bpm > 76:
        print(f"note: {bpm} BPM is a 'peak' tempo; the safe zone is 72-76")
    if bpm < 72:
        print(f"note: {bpm} BPM is below the 72-76 safe zone")
    out = Path(a.out or f"midi/zouk-{a.mood}-{bpm:g}bpm.mid")
    out.parent.mkdir(parents=True, exist_ok=True)
    data, bars = build(a.mood, bpm, a.transpose, a.style)
    out.write_bytes(data)
    print(f"wrote {out}  ({bars} bars, {bars * 4 * 60 / bpm / 60:.1f} min at {bpm:g} BPM, mood={a.mood}, style={a.style}, transpose={a.transpose})")


if __name__ == "__main__":
    main()
