# File MIDI nền zouk — dùng với GarageBand (v1, 2026-11-28)

Thuật ngữ (MIDI, track, velocity, master…) giải thích trong [producing-glossary.md](producing-glossary.md).

File MIDI không phải âm thanh. Nó là **bản nhạc điện tử**: nốt nào, lúc nào, mạnh hay nhẹ. Kéo vào DAW thì DAW sẽ chơi bằng nhạc cụ ảo bạn chọn. Vì vậy bạn có thể đổi tiếng trống, sửa từng nốt, đổi tempo hay tông thoải mái mà không mất chất lượng.

## File có sẵn
| File | Mood | Tempo | Dài |
|---|---|---|---|
| `midi/trong-com-bright-75bpm.mid` | Bright: Cadd9 → Am7 → Dsus4 → Gsus2 | 75 | 4:16 |
| `midi/trong-com-dark-72bpm.mid` | Dark: Am7 → Am7 → Gsus2 → Asus4 | 72 | 4:27 |

Các file giọng C dùng ngũ cung **C – D – E – G – A** (hợp bản Hòa tấu, C major). **Các file `-F-` dùng ngũ cung F – G – A – C – D, khớp bản Trống Cơm truyền thống (F major) → nên dùng các file này.** Tất cả hợp âm đều nằm trong ngũ cung (xem [bob-vu-signature-sound.md](bob-vu-signature-sound.md)).

| `midi/trong-com-heavy-75bpm.mid` | Bright + **heavy** (sub 808 ngân dài, kick mạnh, chất Auler) | 75 | 4:16 |
| `midi/trong-com-dark-heavy-72bpm.mid` | Dark + **heavy** | 72 | 4:27 |
| **`midi/trong-com-F-bright-74bpm.mid`** | Bright, **giọng F** (khớp bản Nguyễn Lan Hương): Fadd9 → Dm7 → Gsus4 → Csus2 | 74 | 4:20 |
| **`midi/trong-com-F-heavy-74bpm.mid`** | Bright + heavy, giọng F | 74 | 4:20 |
| **`midi/trong-com-F-dark-heavy-72bpm.mid`** | Dark + heavy, giọng F (ngũ cung Rê thứ): Dm7 → Dm7 → Csus2 → Dsus4 | 72 | 4:27 |

## Vì sao nghe "không mạnh như Auler"?
MIDI chỉ là **nốt**. Độ "mạnh" đến từ **tiếng nhạc cụ + mix + master**. Số đo các bài Auler:
- **Sub bass**: 40–60% năng lượng dưới 60 Hz. Cần tiếng **808 / sub bass synth ngân dài**, không phải bass ngón.
- **Kick**: kick điện tử sâu (kiểu 808), không phải trống acoustic.
- **Độ to**: master -8 đến -12 LUFS (nén + limiter).

### Làm cho nó "đập" hơn trong GarageBand
1. **Dùng file `heavy`**: bass ngân dài, kick đánh mạnh hơn.
2. **Track Bass**:
   - Bấm vào **tên track** Bass ở cột trái để chọn track (ví dụ "Metro Bass").
   - Mở **Library** (phím `Y`, hoặc icon tủ sách góc trên bên trái).
   - Gõ **"808"** hoặc **"Sub"** vào ô tìm kiếm ở đầu Library. Nếu không ra kết quả, vào **Synthesizer → Bass** và thử các tiếng có chữ Sub / Deep / 808. Tên preset khác nhau tùy phiên bản GarageBand.
   - Bấm một preset rồi Play để nghe thử ngay. Đổi nhạc cụ không làm thay đổi nốt.
   - ⚠ **Kiểm tra quãng tám (octave)**: nếu tên vùng (region) hiện "**Bass (+12 semitones)**" thì GarageBand đang chơi cao lên 1 quãng tám, nên mất sub. Bấm đúp vào vùng đó (hoặc chọn vùng rồi nhấn phím `E`) để mở **Editor / Piano Roll** ở dưới. Ở cột trái của Editor, chọn tab **Region** và đặt **Transpose** về **0**. Nếu vẫn mỏng thì đặt **-12**. (Phím `B` mở **Smart Controls** tức các núm Mix/Effects, không phải Transpose.)
   - ⚠ Lỗi hay gặp: khi đang chọn track Bass mà bấm vào một bộ trống (ví dụ Boutique 808), track Bass sẽ biến thành **trống**. Luôn nhìn tên track ở cột trái **trước khi** chọn tiếng trong Library.
3. **Track Drums**: GarageBand mặc định chọn bộ trống acoustic "SoCal". Đổi sang một **Electronic Drum Kit** có kick 808: gõ "808" vào ô tìm kiếm, ví dụ "Boutique 808" nếu phiên bản của bạn có. Track Trong Com Perc vẫn để bộ acoustic hoặc percussion có conga.
4. **Track Trong Com Perc**: chọn track này, rồi trong Library bấm **Percussion → Latin** (bộ gõ Latin có conga). Nếu nghe im lặng hoặc sai tiếng thì quay về **SoCal**: bộ trống SoCal cũng chơi được nốt conga.
5. **Giảm tiếng chói**: kéo nhỏ volume track shaker/trống cơm. Auler gần như không có dải cao (presence chỉ 1–2%).
6. **Master**: mở Master Track (menu Track → Show Master Track, tên menu có thể khác theo phiên bản), chọn một preset master có nén/limiter, kéo cho to lên. Không để đèn đỏ (clip).
7. **Kiểm tra bằng số liệu**:
   - Xuất bài: Share → Export Song to Disk → WAV.
   - Lưu vào `my-tracks/` (WAV không bị commit).
   - Chạy `python tools/analyze.py my-tracks analysis-results/my-features`.
   - So % sub và LUFS với bài Auler trong [00-style-dna.md](../analysis-results/00-style-dna.md). Claude có thể đọc kết quả và chỉ chỗ cần chỉnh.

## File MIDI này dùng để làm gì?
1. **Học và tập**: nghe groove 3-3-2, cấu trúc Intro → Drop → Breakdown; chỉnh nốt và nghe sự khác biệt.
2. **Làm "hạt giống" cho Suno**:
   - Xuất ra WAV, rồi upload vào Suno (Upload Audio → Cover hoặc Extend).
   - Dùng prompt Trống Cơm trong [01-trong-com.md](../analysis-results/vietnamese/01-trong-com.md).
   - Suno sẽ dựng bài trên groove và cấu trúc của **bạn**, thay vì tự nghĩ ra.
   - Đây cũng là phần sáng tạo của người, giúp quyền tác giả vững hơn ([publishing-and-monetization.md](publishing-and-monetization.md)).
3. **Làm nền cho bản sản xuất trong DAW**:
   - Lấy stem vocal từ bài Suno đã tạo (Suno có tách stem ở gói trả phí, hoặc dùng UVR).
   - Kéo stem vào project GarageBand này, rồi thêm đàn bầu, sáo, mix và master.

## 4 track trong file
| Track | Nội dung | Trong GarageBand chọn nhạc cụ |
|---|---|---|
| **Zouk Drums** | Kick "boom … boom" (phách 1 và 3, thêm 1 nốt đệm nhẹ cuối ô), rim chia **3-3-2**, shaker 16th | Một **Drum Kit** bất kỳ |
| **Trong Com Perc** | Conga thay tạm cho **trống cơm** | Một bộ percussion có conga. Sau này thay bằng sample trống cơm thật |
| **Bass** | Nốt gốc hợp âm theo nhịp kick | Bass (Fingerstyle, Deep Bass, hoặc synth bass để có sub kiểu Auler) |
| **Pentatonic Pad** | Hợp âm sus / add9 / m7, mỗi ô một hợp âm | Pad ấm (Warm Pad, Strings…) |

## Cấu trúc (80 ô nhịp, có marker trong file)
| Ô | Đoạn | Có gì | Gợi ý thêm |
|---|---|---|---|
| 1–4 | Intro | Chỉ trống cơm | Câu a cappella "Tình bằng có cái trống cơm" |
| 5–8 | Intro | Trống cơm + pad quãng 5 trống, chưa bass | Sáo trúc vào |
| 9–24 | Verse | Full groove | Vocal verse 1 |
| 25–28 | Build | Không kick; hai ô cuối clap dồn | Đàn tranh vê tremolo |
| 29–44 | Drop | Full groove | Hook "tang tình" |
| 45–52 | Breakdown | Chỉ pad, **không trống, không bass** | **Đàn bầu solo**: khoảnh khắc chữ ký |
| 53–56 | Build | Rim, shaker, clap dồn | |
| 57–72 | Drop | Full | Vocal nam nữ đối đáp |
| 73–80 | Outro | Trống cơm, shaker, pad quãng 5 trống | Để DJ mix ra |

## Các bước trong GarageBand (Mac)
1. Mở GarageBand, tạo **Empty Project**. Chọn tạm một track Software Instrument.
2. Ở thanh trên cùng, **đặt tempo đúng file (75 hoặc 72)** trước khi kéo file vào. Nếu GarageBand không tự đọc tempo từ file MIDI thì ít nhất nhịp vẫn khớp.
3. **Kéo file `.mid` từ Finder thả vào vùng track.** GarageBand tạo các track tương ứng. Tên menu và hành vi có thể khác nhau tùy phiên bản.
4. Chọn từng track, mở **Library** (phím `Y`) và đổi nhạc cụ theo bảng trên. Track trống mà nghe ra tiếng piano là vì chưa chọn Drum Kit.
5. Bấm Play. Chỉnh tiếng trống, âm lượng từng track cho vừa tai.
6. Khi có vocal (từ Suno hoặc tự thu), kéo file audio vào một track mới.
   - Nếu vocal **khác tông C/Am**, chọn các vùng MIDI rồi chỉnh **Transpose**.
   - Hoặc tạo lại file MIDI đúng tông bằng lệnh `--transpose` (mục dưới).

## Tạo file mới
```bash
python3 tools/make_midi.py --mood bright --bpm 74 --out midi/ten-bai.mid
python3 tools/make_midi.py --mood bright --style heavy --out midi/ten-bai-heavy.mid   # sub 808 + kick mạnh (chất Auler)
python3 tools/make_midi.py --mood dark --bpm 72 --transpose 2 --out midi/ten-bai-D.mid   # lên 2 cung: C→D / Am→Bm
```
- Tempo: 72–76 là vùng an toàn. 77–82 thì script cảnh báo "peak". Trên 82 thì script từ chối.
- `--transpose`: số nửa cung (âm là xuống tông).

## Lưu ý
- Pattern trống là **điểm xuất phát**, không phải chép từ bài tham khảo nào. Nghe và chỉnh theo tai.
  - Thử dời nốt kick hoặc rim một ô 16th.
  - Thử bỏ kick đệm cuối ô.
  - So với bài của Auler hay Kakah trên Rekordbox.
- Groove ổn thì lưu thành pattern riêng của Bob Vu và báo mình để cập nhật script.
