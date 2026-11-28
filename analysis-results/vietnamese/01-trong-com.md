# Trống Cơm — dân ca quan họ Bắc Ninh → Bob Vu Zouk (v1, 2026-11-28)

> ⚠ Bài này **chưa được đo bằng `analyze.py`**, vì chưa có bản thu trong `zouk-training-set/`. Các thông tin dưới đây lấy từ kiến thức chung về bài. Nếu bạn thả bản thu bạn thích vào `zouk-training-set/vietnamese-sources/`, mình sẽ đo BPM, key, thang âm thật và chỉnh lại file này.

## Đặc điểm bài gốc
| | |
|---|---|
| Thể loại | Dân ca quan họ Bắc Ninh. Bài rất phổ biến, được hát nhiều phiên bản (đơn ca, tốp ca, phối mới) |
| Nhịp | **2/4**, nhanh vừa, vui → ghép 2 ô 2/4 thành 1 ô 4/4 |
| Thang âm | Ngũ cung, sáng, vui |
| Nội dung | Bài hát tình tứ. Mượn hình ảnh **trống cơm** (loại trống có bịt cơm nếp trên mặt để chỉnh âm) và đàn con xít, con nhện để nói chuyện nhớ thương người yêu |
| Hook tự nhiên | Câu đệm **"tang tình"** và **"ấy mấy"** là các âm tiết đệm lặp lại. Rất hợp làm **vocal chop**, giống cách Auler cắt vocal thành hook |
| Bản quyền | Làn điệu và lời là **dân gian, khuyết danh** → dùng tự do. Bản thu cụ thể của ca sĩ/hãng thì có chủ, nên đừng sample bản thu người khác nếu định kiếm tiền |

## Quyết định phối
- **Mood: Bob Vu Bright** (Raffro × dân ca), vì bài vui, tình tứ. Có thêm phương án Dark ở cuối.
- **Tempo 75 BPM** (vùng an toàn 72–76). Vì Suno hát lại từ đầu nên không có chuyện kéo giãn audio. Bài gốc vui và nhanh, ở 75 BPM sẽ thành bản zouk mượt, tình tứ hơn. Nếu muốn bản "peak" cho cuối buổi thì thử 78.
- **Trống cơm thật làm percussion chữ ký**: tên bài chính là nhạc cụ. Đặt tiếng trống cơm (trống gỗ hai mặt, tiếng "bộp" ấm) làm lớp percussion trên groove zouk, và dùng trống cơm solo ở intro.
- **Đối đáp nam/nữ** (liền anh, liền chị) theo tinh thần quan họ: giọng nữ hát chính, giọng nam đáp lại.
- Breakdown: **đàn bầu** luyến lại giai điệu câu "em nhớ thương ai". Build: **đàn tranh** vê tremolo. Intro và outro: **sáo trúc**.
- Hòa âm: chỉ dùng các hợp âm sus / add9 / 6 / m7 nằm trong ngũ cung (xem [bob-vu-signature-sound.md](../../docs/bob-vu-signature-sound.md)). Bass drone trên nốt chủ.

## Suno prompt (Bright — bản chính)

**Style of Music**
```
bright vietnamese folk zouk, 75 BPM, major pentatonic, traditional northern vietnamese quan ho folk song, playful flirtatious female folk vocal with ornamented melisma, male call and response, vietnamese two-headed barrel drum percussion layered over syncopated brazilian zouk groove, bamboo flute hook, dan tranh zither tremolo build, dan bau monochord pitch bends in the breakdown, warm bass drone, sus and add9 chords only, airy joyful mix, brazilian zouk dance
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
dark cinematic vietnamese folk zouk, 72 BPM, minor pentatonic, haunting slow rendition of a northern vietnamese quan ho folk song, breathy female folk vocal with ornamented melisma, deep sub bass drone, minimal syncopated zouk groove, distant barrel drum, dan bau monochord lead in a long bass-less breakdown, open fifth pads, melancholic and sensual, spacious dark mix, brazilian zouk dance
```
Biến bài vui thành nỗi nhớ da diết, nhấn vào câu "em nhớ thương ai, đôi con mắt lim dim".

## File MIDI nền cho GarageBand
`midi/trong-com-bright-75bpm.mid` và `midi/trong-com-dark-72bpm.mid` (tạo bằng `tools/make_midi.py`). Hướng dẫn: [docs/midi-guide.md](../../docs/midi-guide.md).

## Log thử nghiệm
| Ngày | Phương án | Suno version | Link | Giữ lại | Bỏ đi | Chỉnh lần sau |
|---|---|---|---|---|---|---|
| | | | | | | |
