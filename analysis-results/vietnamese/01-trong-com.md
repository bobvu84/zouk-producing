# Trống Cơm — dân ca quan họ Bắc Ninh → Bob Vu Zouk (v2, 2026-11-28)

## Số đo 4 bản thu tham khảo
Đo bằng `analyze.py` (bản thu nằm trong `zouk-training-set/vietnamese-sources/trong com/`, không commit). Raw data: [features/vietnamese/](../features/vietnamese/).

| Bản thu | Loại | Tempo (BPM) | Giọng (Key) | Độ to (LUFS) | Sub / Bass / Low-mid | Ghi chú |
|---|---|---|---|---|---|---|
| **Nguyễn Lan Hương — Trống cơm** | Dân ca truyền thống, có lời | **69.8** (hoặc 143.6 nếu đếm 2/4) | **F major (độ tin cậy 0.92 — rất chắc)** | -13.7 | 9% / 33% / **50%** | **Bản chuẩn để làm zouk.** Năng lượng trung trầm (giọng hát) chiếm một nửa, gần như không có sub |
| Trống Cơm — Hòa tấu | Không lời | 76.0 (hoặc 152) | C major (0.66) | -11.1 | 5% / 52% / 41% | Nằm đúng vùng zouk; hợp cho bản không lời |
| Fly D — "Anh Trai Vượt Ngàn Chông Gai" version | Bản phối hiện đại (pop/rap) | 89.1 ⚠ (không chắc) | G minor (0.64) | -13.1 (LRA 12.2) | 22% / 31% / 41% | Phối dày; cao trào dồn về cuối (2:29 →) |
| Tiêu Kim — "Ngày Vui Gieo Hạt" (xẩm đương đại) | **Bài khác**, có tiếng trống cơm, đàn nhị, phách | 66 / 99 ⚠ | D major | -14.5 | 21% / 33% / 44% | Không phải bài Trống Cơm. Dùng làm **tham khảo âm sắc trống cơm** và xẩm. Thang âm đo được rất rõ ngũ cung D–E–F♯–A–B |

**Phát hiện chính:**
1. **Bài Trống Cơm truyền thống tự nhiên đã nằm sát vùng zouk.** 69.8 BPM chỉ cần tăng 6% là thành **74 BPM**. Nếu đếm theo nhịp 2/4 nhanh (143.6) thì half-time ra 71.8. Hai cách đều rơi vào vùng an toàn 72–76.
2. **Giọng F major**, thang âm đo được nghiêng rõ về **F – C – A – G – D** = **ngũ cung Fa (F major pentatonic)**. Hợp âm Bob Vu nên dùng: **Fadd9, Dm7, Gsus4, Csus2** (xem [bob-vu-signature-sound.md](../../docs/bob-vu-signature-sound.md)).
3. **Bản gốc gần như không có sub** (9%, so với Auler 40–60%). Phần bản zouk phải **thêm vào** là sub bass/808 và kick. Giọng hát và giai điệu đã có sẵn.

## Đặc điểm bài gốc
| | |
|---|---|
| Thể loại | Dân ca quan họ Bắc Ninh. Bài rất phổ biến, được hát nhiều phiên bản (đơn ca, tốp ca, phối mới) |
| Nhịp (Time Signature) | **2/4**, vui → ghép 2 ô 2/4 thành 1 ô 4/4 |
| Thang âm (Scale) | Ngũ cung Fa (F major pentatonic: F G A C D) theo bản Nguyễn Lan Hương |
| Nội dung | Bài hát tình tứ. Mượn hình ảnh **trống cơm** (loại trống có bịt cơm nếp trên mặt để chỉnh âm) và đàn con xít, con nhện để nói chuyện nhớ thương người yêu |
| Hook tự nhiên | Câu đệm **"tang tình"** và **"ấy mấy"** là các âm tiết đệm lặp lại. Rất hợp làm **vocal chop**, giống cách Auler cắt vocal thành hook |
| Bản quyền | Làn điệu và lời là **dân gian, khuyết danh** → dùng tự do. Bản thu cụ thể của ca sĩ/hãng thì có chủ, nên đừng sample bản thu người khác nếu định kiếm tiền |

## Quyết định phối
- **Mood: Bob Vu Bright** (Raffro × dân ca), vì bài vui, tình tứ. Có thêm phương án Dark ở cuối.
- **Tempo 74 BPM**: bản gốc 69.8 BPM, chỉ tăng 6%, nên kể cả khi dùng vocal thật (tách stem) thì giọng vẫn tự nhiên. Nếu muốn bản "peak" cho cuối buổi thì thử 78.
- **Giọng F major** (giữ đúng tông bản gốc để dùng được vocal tách stem). MIDI nền dùng file `-F-` (đã dịch giọng, transpose +5).
- **Trống cơm thật làm percussion chữ ký**: tên bài chính là nhạc cụ. Đặt tiếng trống cơm (trống gỗ hai mặt, tiếng "bộp" ấm) làm lớp percussion trên groove zouk, và dùng trống cơm solo ở intro.
- **Đối đáp nam/nữ** (liền anh, liền chị) theo tinh thần quan họ: giọng nữ hát chính, giọng nam đáp lại.
- Breakdown: **đàn bầu** luyến lại giai điệu câu "em nhớ thương ai". Build: **đàn tranh** vê tremolo. Intro và outro: **sáo trúc**.
- Hòa âm: chỉ dùng các hợp âm sus / add9 / 6 / m7 nằm trong ngũ cung (xem [bob-vu-signature-sound.md](../../docs/bob-vu-signature-sound.md)). Bass drone trên nốt chủ.

## Suno prompt (Bright — bản chính)

**Style of Music**
```
bright vietnamese folk zouk, 74 BPM, F major pentatonic, traditional northern vietnamese quan ho folk song, playful flirtatious female folk vocal with ornamented melisma, male call and response, vietnamese two-headed barrel drum percussion layered over syncopated brazilian zouk groove, bamboo flute hook, dan tranh zither tremolo build, dan bau monochord pitch bends in the breakdown, warm bass drone, sus and add9 chords only, airy joyful mix, brazilian zouk dance
```

**Exclude Styles**
```
western pop chords, trap, EDM drop, rock guitar, auto-tune, dark heavy sub
```

**Lyrics / Structure**

Lời dân gian, dùng tự do. Câu 1 là đoạn phổ biến nhất; các đoạn sau có nhiều dị bản, **hãy đối chiếu với bản bạn thích** rồi điền vào.
```
[Intro: solo barrel drum pattern, then bamboo flute motif, no bass]
[Intro: a cappella female vocal, free rhythm]
Tình bằng có cái trống cơm

[Verse 1: zouk groove fades in, female lead]
Tình bằng có cái trống cơm, khen ai khéo vỗ, ấy mấy bông mà nên bông
Một bầy tang tình con xít, ấy mấy lội, lội sông, ấy mà đi tìm
Em nhớ thương ai, đôi con mắt, ấy mấy lim dim
Chứ đêm nằm tơ tưởng, ấy mấy đi tìm, tìm người thương

[Build: dan tranh tremolo rising, male voice answers]
(câu đáp của giọng nam — điền dị bản bạn chọn)

[Drop: full groove, warm bass, chopped vocal hook]
Tang tình, tang tình... ấy mấy... tang tình

[Verse 2: female lead with male call and response]
(đoạn lời thứ hai — điền dị bản bạn chọn)

[Breakdown: bass drops out, dan bau monochord sings the melody, pads only]

[Build: barrel drum and flute return]

[Drop: full groove, female and male together, vocal chop hook]
Tang tình, tang tình... tìm người thương

[Outro: bamboo flute and a cappella echo "trống cơm", barrel drum alone]
[End]
```

## Settings gợi ý
- Instrumental: OFF. Generate **6–10 lần**: Suno hát tiếng Việt và luyến láy quan họ không ổn định, nên cần chọn lọc.
- Weirdness ~45%, Style Influence ~65%.
- Nếu Suno phát âm sai tiếng Việt: viết thêm `clear vietnamese pronunciation` vào Style, hoặc tách câu dài thành câu ngắn.
- Nếu Suno không ra tiếng trống cơm: đổi thành `traditional wooden hand drum`. Nếu vẫn không được, sau này thêm sample trống cơm thật trong DAW.
- Suno có thể nhận ra lời quen và chặn. Lời này là dân gian, nhưng nếu bị chặn, thử ngắt câu khác đi hoặc chỉ giữ câu đầu và phần "tang tình".

## Phương án Dark (thử thêm)
```
dark cinematic vietnamese folk zouk, 72 BPM, D minor pentatonic, haunting slow rendition of a northern vietnamese quan ho folk song, breathy female folk vocal with ornamented melisma, deep sub bass drone, minimal syncopated zouk groove, distant barrel drum, dan bau monochord lead in a long bass-less breakdown, open fifth pads, melancholic and sensual, spacious dark mix, brazilian zouk dance
```
Biến bài vui thành nỗi nhớ da diết, nhấn vào câu "em nhớ thương ai, đôi con mắt lim dim".

## File MIDI nền cho GarageBand
**Dùng các file giọng F (khớp bản Nguyễn Lan Hương):** `midi/trong-com-F-bright-74bpm.mid`, `midi/trong-com-F-heavy-74bpm.mid` (sub 808 kiểu Auler), `midi/trong-com-F-dark-heavy-72bpm.mid`. Các file cũ giọng C hợp với bản Hòa tấu (C major, 76 BPM). Tạo bằng `tools/make_midi.py`. Hướng dẫn: [docs/midi-guide.md](../../docs/midi-guide.md).

## Log thử nghiệm
| Ngày | Phương án | Suno version | Link | Giữ lại | Bỏ đi | Chỉnh lần sau |
|---|---|---|---|---|---|---|
| | | | | | | |
