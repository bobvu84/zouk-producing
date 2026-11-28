# Style DNA — Auler vs Raffro vs Kakah vs InfinityZ

Số liệu đo bằng [tools/analyze.py](../tools/analyze.py) trên 14 bài trong `zouk-training-set/` (2026-11-28).
Raw data: [features/](features/). Đây là **số đo**, không phải "nghe" — tính từ waveform (librosa + ffmpeg EBU R128).

## Bảng tổng hợp

| Style | Bài | BPM | Key | LUFS | Sub (<60Hz) | Bass (60–250) | Low-mid (250–2k) | Độ sáng (centroid) | Thời lượng |
|---|---|---|---|---|---|---|---|---|---|
| Auler | Good Girl | 80.7 | G# min | -10.0 | **60%** | 29% | 9% | 2148 Hz | 4:08 |
| Auler | She Can Love U | 78.3 | G min | -10.7 | 43% | 40% | 14% | 2278 | 3:43 |
| Auler | Staying Alive | 80.7 | F min | **-8.4** | 52% | 33% | 13% | 1902 | 3:26 |
| Auler | Time (Ruined) | 78.3 | A min | -11.9 (LRA 13) | 51% | 30% | 16% | 1990 | 4:34 |
| Auler | This Dance | 76.0 | D# maj | -10.2 | 39% | **49%** | 10% | **1675** | 4:24 |
| Raffro | Coco Jamboo | 80.7 | D maj | **-15.7** | 38% | 35% | 17% | **3353** | **6:00** |
| Raffro | Endless Love | 76.0 | G min | -14.1 | 41% | 34% | 19% | 2800 | 5:22 |
| Raffro | Still Loving You | 83.4 | G# min | -10.2 | 20% | 38% | **36%** | 2110 | 4:49 |
| Kakah | Dançando Lambada | 83.4 | E min | -9.6 | 29% | 42% | 26% | 2337 | **2:33** |
| Kakah | P do Pecado | ~75 / ~99 ⚠ | C maj | -9.6 | 29% | 31% | 35% | 1978 | 2:23 |
| Kakah | Tabater (instr.) | 80.7 | F# min | -11.5 (LRA 2.2) | 49% | 36% | 12% | 1807 | 3:03 |
| *(Alex Zouka)* | Why Now | 95.7 | F min | -14.8 | 20% | 44% | 32% | 2940 | 4:30 |
| InfinityZ | Between The Void | ~75 / ~99 ⚠ | D# maj | -9.7 | 48% | 44% | **6%** | 2592 | 4:36 |
| InfinityZ | Lost In Your Motion | ~75 / ~99 ⚠ | D# min | -9.8 | 31% | 32% | 29% | 2774 | 4:50 |

⚠ Tempo nhập nhằng 4:3 — nhịp 3-3-2 của zouk tạo ra xung giả ở 4/3 tempo thật. Tap tempo trong DAW để chốt.
*"Why Now" là của DJ Alex Zouka, nằm trong folder kakah-style — mình vẫn phân tích nhưng tách riêng khi rút style Kakah.*

## Chân dung từng phong cách (rút từ số liệu)

### Auler — "dark, sub-heavy, cinematic electro-zouk"
- **Sub bass cực nặng**: 40–60% năng lượng nằm dưới 60 Hz; dải presence (2–6 kHz) chỉ 1–2.6% → tối, sâu, ít chói.
- **Toàn minor key** (trừ This Dance), 76–81 BPM, master lớn (-8.4 đến -12 LUFS).
- **Cấu trúc drop/break rõ**: breakdown thường *rút hẳn bass* (low-end tụt về 0.00–0.03) rồi drop lại full sub → tạo "hơi thở" cho dancer.
- Kick thưa, nhiều khoảng trống (Time: `X...X.X.X...X...`) — groove để bass và pad gánh.
- Nguồn remix đa dạng: tech-house (Good Girl), disco (Staying Alive), nhạc phim (Time — A minor, đúng key bản gốc), R&B.
- ID3 genre tự gắn: "Ambient", "ElectroZouk".

### Raffro — "bright, nostalgic pop-cover zouk edits, DJ-length"
- **Sáng nhất** (centroid 2800–3350 Hz), nhiều high/air hơn hẳn Auler.
- **Master nhỏ, giữ dynamic** (-14 đến -16 LUFS ở 2/3 bài) — kiểu "edit" cho DJ, không đè limiter.
- **Bài dài 5–6 phút**, intro dài (Coco Jamboo: ~96 giây đầu *không bass*) để DJ mix.
- Energy phẳng, groove liên tục (Endless Love LRA 3.4) — ưu tiên flow cho dancer hơn là drop kịch tính.
- Nguồn: hit pop/rock 80–90s (Endless Love, Coco Jamboo, Still Loving You). Album tag "Eletrozouk".

### Kakah — "short, punchy, Brazilian-rooted zouk remakes"
- **Ngắn: 2:20–3:00** — kiểu radio/edit gọn.
- **Low-mid dày** (26–35%) → vocal/nhạc cụ giai điệu ở trung âm nổi rõ; onset dày nhất (4.27/s) → nhiều percussion.
- Master lớn -9.6 LUFS, energy vào drop sớm (sau ~40 giây) và giữ cao.
- Gốc Brazil: lambada, nhạc Brazil cover; có bản instrumental hypnotic (Tabater: energy gần như phẳng, LRA 2.2).

### InfinityZ — "neozouk, long hypnotic builds, cinematic/alt-rock flavour"
- Cả hai bài D# (Eb) — có thể là thói quen key.
- **Build dài, plateau cao** (Lost in Your Motion: 66–143s giữ HIGH), breakdown muộn ở ~3:20.
- Hai cực âm sắc: Between The Void scoop mid gần hết (low-mid 6%, 92% năng lượng là bass) — rất "phim"; Lost in Your Motion cân bằng, nhiều air nhất (2.6%).
- Genre tag: "Zouk, Neozouk", "Alternative Rock".

## Mẫu số chung (Zouk DNA cho mọi prompt)
- Tempo đo được ở tập tham khảo: 76–84 BPM. **Nhưng theo quan sát thực tế của Bob Vu trên sàn nhảy, vùng an toàn là 72–76 BPM**, chỉ thỉnh thoảng lên 78–82. Mọi prompt Bob Vu mới dùng vùng 72–76.
- Groove: kick + rim/snare kiểu **3-3-2 syncopation**, hi-hat/shaker 16th nhẹ.
- Minor key chiếm 9/14 bài.
- Form: Intro (8–16 bar, thường ít bass) → Build → Drop → Breakdown (rút bass) → Drop 2 → Outro (8 bar).
- Độ dài 3:30–5:00 cho bản DJ-ready.

## Hướng cho DJ Bob Vu
Xem [bob-vu-style/](bob-vu-style/) — các công thức blend (ví dụ: sub & breakdown của Auler + độ sáng/nostalgia của Raffro + độ gọn của Kakah).
