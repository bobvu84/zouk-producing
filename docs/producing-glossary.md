# Tutorial: thuật ngữ cơ bản trong sản xuất nhạc (Music Production Basics)

Viết cho DJ Bob Vu, một DJ bắt đầu học sản xuất (production). Mỗi thuật ngữ ghi **tiếng Việt (English term)**. Các ví dụ dùng số liệu thật từ bài Auler và Trống Cơm trong repo.

---

## 0. Bức tranh tổng: một bài nhạc được làm ra thế nào (Production Workflow)

```
Sáng tác        Phối khí          Chọn âm thanh       Thu âm          Hòa âm / Mix     Master
(Composition) → (Arrangement)  →  (Sound Design)  →  (Recording)  →  (Mixing)    →   (Mastering)
giai điệu,      đoạn nào có gì:   tiếng kick nào,     vocal, đàn      cân bằng các      làm bài to,
hợp âm, lời     intro, drop…      bass nào…           bầu thật…       track với nhau    đều, sẵn phát
```
- File MIDI Trống Cơm mình tạo = **Phối khí (Arrangement)**.
- Chọn tiếng 808 trong GarageBand = **Chọn âm thanh (Sound Design)**.
- Kéo to nhỏ từng track = **Mix**.
- Cho cả bài to lên ở cuối = **Master**.

---

## 1. Nhịp và thời gian (Rhythm & Time)

| Thuật ngữ | Nghĩa |
|---|---|
| **Tempo / BPM** (Beats Per Minute) | Tốc độ bài: số phách trong một phút. Zouk Bob Vu: **72–76 BPM** |
| **Phách (Beat)** | Một nhịp đếm "1, 2, 3, 4". Là chỗ bạn gật đầu, dậm chân theo |
| **Ô nhịp (Bar / Measure)** | Một nhóm phách. Bài 4/4 thì 1 ô = 4 phách |
| **Số chỉ nhịp (Time Signature)** | Ví dụ 4/4, 2/4, 3/4 |
| **Nốt móc kép (16th note)** | 1/4 phách. 1 ô 4/4 = 16 nốt móc kép, là "lưới 16 ô" trong các file phân tích |
| **Đảo phách (Syncopation)** | Nhấn vào chỗ "lệch", không trùng phách chính. Linh hồn của zouk |
| **Half-time** | Trống viết sao cho cảm giác nhịp chậm đi một nửa, còn giai điệu giữ nguyên (xem [vietnamese-remix-guide.md](vietnamese-remix-guide.md) mục 5) |

### Time signature có phải là "nhịp bài hát" không?
**Đúng.** Người Việt nói "bài này nhịp 2/4", "nhịp 3/4 (valse)", đó chính là **time signature**.
- **Số trên**: mỗi ô nhịp có mấy phách (4/4 = 4 phách).
- **Số dưới**: loại nốt nào được tính là 1 phách (4 = nốt đen, quarter note).
- Đếm thử: 4/4 là "**1** 2 3 4 | **1** 2 3 4"; 3/4 là "**1** 2 3 | **1** 2 3" (valse).

⚠ Đừng nhầm với **tempo**. Time signature cho biết *đếm mấy*, tempo cho biết *đếm nhanh hay chậm*. Ô "Time Signature: 4/4" trong GarageBand là cái này. Zouk luôn là 4/4.

### Groove là gì?
**Groove** là *cảm giác lắc lư, cuốn theo* của nhịp, thứ làm người ta muốn nhảy. Nó tạo ra từ:
- **Pattern** (mẫu nhịp): nốt nào đánh ở ô nào trong lưới 16 ô.
- **Độ mạnh nhẹ (Velocity)**: có nốt nhấn, có nốt nhẹ.
- **Độ lệch nhỏ về thời gian (Swing / Timing)**: không quá thẳng như máy.

Groove zouk: chia **3-3-2** trên lưới 16 ô, lắc lư chứ không thẳng như nhạc dance. Hai bài cùng tempo 74 BPM có thể có groove khác hẳn nhau.

### "3-3-2" là gì? Chính là "bum… chick-chick" của zouk
Chia mỗi **phách (beat)** thành 4 ô nhỏ, gọi là **nốt móc kép (16th note)**. Hai phách có 8 ô. Zouk đánh 3 tiếng trong 8 ô đó:

```
Ô (16th):   1   2   3   4   5   6   7   8
Đếm:        1   e   &   a   2   e   &   a
Tiếng:     BUM  .   .  CHICK .   .  CHICK .
           |--- 3 ---|--- 3 ---|-- 2 --|
```
- Các số **3, 3, 2** là **khoảng cách** giữa các tiếng, tính bằng số ô. "Bum" đến "chick" đầu là 3 ô, "chick" đầu đến "chick" sau là 3 ô, "chick" sau đến "bum" kế tiếp là 2 ô. Cộng lại 3 + 3 + 2 = 8 ô = 2 phách.
- Mỗi ô nhịp 4/4 có 16 ô nên lặp **2 lần**: bum…chick-chick, bum…chick-chick.
- Vì chia không đều (3-3-2 thay vì 2-2-2-2) nên tiếng "chick" rơi **lệch khỏi phách**. Chính sự lệch này tạo cảm giác lắc lư, kéo dài, rất "zouk". Nhạc house thì kick đều 4 tiếng mỗi ô (2-2-2-2 tính theo 8th), nghe thẳng.
- Nhịp này còn có tên **tresillo**, là gốc chung của nhiều nhịp Latin, Caribbean và Phi châu (kizomba, reggaeton, dancehall…).
- Trong file MIDI: **kick** đánh ô 1 và 9 ("bum"), **rim** đánh ô 4, 7, 12, 15 ("chick-chick").

---

## 2. Track và nhạc cụ trong DAW (Tracks & Instruments)

| Thuật ngữ | Nghĩa |
|---|---|
| **DAW** (Digital Audio Workstation) | Phần mềm "phòng thu": GarageBand, Logic, Ableton… |
| **Track** (rãnh / kênh) | Một hàng ngang trong DAW, chứa **một** nhạc cụ hoặc âm thanh. Bài nhạc = nhiều track chồng lên nhau |
| **MIDI track / Software Instrument track** | Track chứa **nốt nhạc** (MIDI), được chơi bằng **nhạc cụ ảo** (virtual instrument). Đổi nhạc cụ thoải mái |
| **Audio track** | Track chứa **âm thanh thật đã thu** (giọng hát, file WAV). Không đổi nhạc cụ được |
| **MIDI** | "Bản nhạc điện tử": nốt gì, lúc nào, mạnh bao nhiêu. **Không phải âm thanh** |
| **Library / Patch / Preset** | Thư viện tiếng nhạc cụ có sẵn trong GarageBand (phím `Y`) |

### "Track Bass" là gì?
Là **track chứa đường bass**: các nốt trầm nhất, làm nền cho bài. Trong file MIDI Trống Cơm, track tên "Bass" chơi nốt gốc của hợp âm theo nhịp kick.

### "Track Drums" là gì?
Là **track chứa bộ trống** (kick, rim, shaker…). Một track drums chơi được cả bộ trống, vì mỗi nốt MIDI ứng với một trống: nốt 36 = kick, 37 = rim, 82 = shaker…

---

## 3. Bass, Sub, 808

| Thuật ngữ | Nghĩa |
|---|---|
| **Bass** | Âm trầm. Nhạc cụ bass có thể là bass điện (electric bass), bass ngón (fingered bass) hay bass synth |
| **Sub bass** (sub) | Phần trầm **dưới ~60 Hz**: nghe thì ít, **cảm** thì nhiều (rung ngực, rung sàn). Bài Auler có **40–60%** năng lượng ở vùng này |
| **808** | Từ máy trống **Roland TR-808** (1980). Tiếng kick của nó trầm, ngân dài như một nốt bass. Ngày nay "808" nghĩa là **tiếng bass/kick trầm, ngân dài kiểu đó**, rất phổ biến trong hip-hop, trap, và electro-zouk |
| **Synth bass** | Bass tạo bằng máy tổng hợp âm (synthesizer) |

### "Gõ 808 hoặc Sub" là gì?
Là **gõ chữ "808" hoặc "Sub" vào ô tìm kiếm (search box) của Library** trong GarageBand. Bạn đang tìm tiếng bass trầm, ngân dài, thay cho tiếng bass ngón mặc định nghe mỏng. Đây là thay đổi làm bài "đập" giống Auler nhất.

---

## 4. Bộ trống (Drums)

| Tiếng Việt | English | Vai trò trong zouk |
|---|---|---|
| Trống cái / trống bass | **Kick** (kick drum, bass drum) | "Boom": phách mạnh, dancer bước theo |
| Trống lẫy | **Snare** | "Chát", thường ở phách 2 và 4 trong pop |
| Gõ vành trống | **Rimshot / Rim** | "Chi": tiếng gõ khô, chia 3-3-2 trong zouk |
| Vỗ tay | **Clap** | Thay hoặc chồng lên snare |
| Chũm chọe chân | **Hi-hat** | "Tss" đều đều, giữ nhịp nhỏ |
| Lắc | **Shaker** | "Sh-sh-sh" liên tục, tạo độ "rắc" mịn ở dải cao |
| Bộ gõ | **Percussion** | Conga, bongo, **trống cơm**, phách, mõ… |
| Bộ trống | **Drum kit** | Cả bộ. Có bộ thật (**acoustic**) và bộ điện tử (**electronic**) |
| Máy trống | **Drum machine** | Máy tạo tiếng trống điện tử (TR-808, TR-909…) |

### "Trống điện tử có kick 808" là gì?
Là **bộ trống điện tử (Electronic Drum Kit)** dùng tiếng kick lấy từ (hoặc mô phỏng) máy Roland TR-808: trầm, tròn, ngân. Bộ trống acoustic mặc định có kick ngắn, "bộp", ít sub. Vì vậy bản MIDI nghe "hiền" hơn Auler.

---

## 5. Tần số và cân bằng (Frequency & Balance)

**Tần số (Frequency)** đo bằng **Hz**: thấp là trầm, cao là chói. Mình chia làm 5 vùng (bands) trong các file phân tích:

| Vùng | Hz | Nghe thấy gì | Auler | Trống Cơm (bản gốc Nguyễn Lan Hương) |
|---|---|---|---|---|
| **Sub** | 20–60 | Rung ngực | **40–60%** | 9% |
| **Bass** | 60–250 | Thân bass, kick | 29–49% | 33% |
| **Low-mid** (trung trầm) | 250–2k | Giọng hát, đàn, hợp âm | 9–16% | **50%** |
| **Presence** (trung cao) | 2k–6k | Độ rõ, chói, tiếng "chi" của rim | 1–3% | 7% |
| **Air** (cao) | 6k–11k | Shaker, hi-hat, hơi thở | <1% | 1.4% |

**Độ sáng (Spectral centroid)** là "trọng tâm" tần số. Số càng thấp thì bài càng tối, ấm (Auler ~1700–2300 Hz). Số cao thì sáng, chói (Raffro ~2800–3350 Hz).

### "Kéo nhỏ shaker" là gì? Để làm gì?
- **Kéo nhỏ** = giảm **âm lượng (volume)** của track shaker, bằng **thanh âm lượng (fader)** của track đó.
- **Để làm gì**: shaker nằm ở dải cao (air). Bài Auler gần như không có dải cao (presence + air < 3%), nên nghe tối, sâu, "đặc". Shaker to quá sẽ làm bài sáng, mỏng, mất chất Auler. Kéo nhỏ thì sub bass và kick được nổi lên.
- Đây gọi là **cân bằng (Balance)**, việc cơ bản nhất của Mix.

---

## 6. Mix và Master

| Thuật ngữ | Nghĩa |
|---|---|
| **Mix / Mixing** (hòa âm) | Chỉnh từng track để chúng hợp nhau: to nhỏ (**volume**), trái phải (**pan**), cắt bớt tần số (**EQ**), nén (**compression**), vang (**reverb**) |
| **EQ** (Equalizer) | Tăng hoặc giảm từng vùng tần số. Ví dụ cắt bớt sub của pad để sub bass rõ hơn |
| **Compressor** (bộ nén) | Làm phần to nhỏ lại, phần nhỏ to lên → âm thanh **đều và chắc** hơn |
| **Limiter** (bộ giới hạn) | Compressor cực mạnh, đặt một **"trần nhà" (ceiling)**: không cho âm thanh vượt quá mức đó. Nhờ vậy kéo cả bài to lên mà không bị vỡ |
| **Clipping** (vỡ tiếng) | Âm thanh vượt mức tối đa (0 dB) → rè, méo. Trong DAW là **đèn đỏ** |
| **Headroom** | Khoảng trống còn lại trước khi chạm mức tối đa |
| **Master track / Master bus** | **Track tổng cuối cùng**: mọi track đổ về đây trước khi thành bài hoàn chỉnh |
| **Mastering** | Bước cuối: xử lý trên master (EQ, nén, limiter) để bài **to, đều, cân bằng** và sẵn sàng phát hành |

### "Master" là gì? "Chưa xử lý master" là gì?
- **Master** = tổng của tất cả các track. Hình dung mỗi track là một ống nước, master là bể chung.
- **Chưa xử lý master** = để bể chung "thô": chưa có compressor, chưa có limiter. Bài nghe **nhỏ, lỏng, không đập**, dù từng track nghe ổn.

### Limiter để làm gì?
Để **kéo bài to lên tối đa mà không vỡ tiếng**. Limiter chặn các đỉnh (peaks) như tiếng kick, nên cả bài được đẩy lên gần trần nhà. Các bài club như Auler gần như luôn dùng limiter mạnh ở master.

### "Master -8 đến -12 LUFS" là sao?
- **LUFS** (Loudness Units relative to Full Scale) là đơn vị đo **độ to cảm nhận** của cả bài, giống tai người nghe.
- Luôn là **số âm**. **Càng gần 0 thì càng to**: -8 LUFS to hơn -14 LUFS.
- So sánh từ số liệu trong repo:
  - **Auler: -8.4 đến -11.9 LUFS** → rất to, kiểu club (nén và limiter mạnh).
  - **Raffro: -14 đến -16 LUFS** → nhỏ hơn, giữ dynamic.
  - **Trống Cơm bản gốc: -13.7 LUFS**.
- **Spotify, YouTube tự cân âm lượng (normalization)** về khoảng -14 LUFS. Bài to quá sẽ bị vặn nhỏ lại, nên to không phải lúc nào cũng tốt. Nhưng khi DJ chơi ở club, bài master to sẽ nghe "đập" hơn bài nhỏ.
- **LRA** (Loudness Range) = độ chênh giữa đoạn nhỏ và đoạn to. Ví dụ "Time" của Auler LRA 13 → rất kịch tính.

---

## 7. Cấu trúc bài (Song Structure / Arrangement)

| Tiếng Việt | English | Trong zouk |
|---|---|---|
| Mở đầu | **Intro** | Thường chưa có bass, để DJ mix vào |
| Đoạn kể | **Verse** | Vocal kể chuyện, groove vừa phải |
| Điệp khúc | **Chorus** | Đoạn hay, dễ nhớ nhất |
| Câu móc | **Hook** | Câu hoặc giai điệu ngắn "ám" tai (ví dụ "tang tình") |
| Dồn lên | **Build / Build-up** | Tăng căng thẳng trước drop |
| Bùng nổ | **Drop** | Bass và trống full, mạnh nhất |
| Lắng xuống | **Breakdown** | **Rút bass**, chỉ còn pad hoặc giai điệu → "hơi thở" cho dancer |
| Kết | **Outro** | Mỏng dần, để DJ mix ra |

---

## 8. Vocal chop là gì? "Tang tình… ấy mấy…" làm vocal chop là sao?

**Vocal chop** (cắt giọng hát) = **cắt nhỏ** giọng hát thành từng âm tiết hay từng mẩu ngắn, rồi **sắp xếp lại theo nhịp** như một nhạc cụ. Có thể đổi cao độ (**pitch**) hoặc thêm hiệu ứng (vang, delay). Mẩu giọng không còn là "câu hát" nữa mà thành một **hook nhịp điệu**.

Ví dụ với Trống Cơm:
```
Câu gốc:       "Một bầy tang tình con xít, ấy mấy lội lội sông…"
Cắt ra:        [tang] [tình] [ấy] [mấy]
Xếp lại lên lưới 3-3-2 của zouk (16 ô = 1 ô nhịp):
ô:     1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16
chop: tang .  .  tình .  . ấy  .  tang .  .  tình .  . mấy .
→ một hook lặp lại trong Drop, dancer nghe là nhận ra bài
```

**Làm trong GarageBand:**
1. Kéo file giọng hát (audio) vào một track.
2. Đặt đầu phát (playhead) ở đầu âm "tang", chọn **Split at Playhead** (menu Edit, phím tắt thường là ⌘T), rồi cắt tiếp ở cuối âm. Tên menu có thể khác tùy phiên bản.
3. Copy mẩu "tang" và dán vào đúng các ô trên lưới. Làm tương tự với "tình", "ấy", "mấy".

**Làm trong Suno:** ở đoạn Drop, viết `[Drop: chopped vocal hook]` và dòng lời `Tang tình, tang tình… ấy mấy… tang tình`. Suno sẽ cố hát kiểu lặp, ngắt quãng.

**"Giống cách Auler cắt vocal thành hook"**: trong các prompt Auler, mình mô tả "chopped vocal hook". ⚠ Đây là **suy luận** từ cấu trúc và số liệu, chưa được xác nhận bằng tai, vì mình không nghe được. Bạn nghe lại "Good Girl" hay "She Can Love U": nếu thấy một mẩu giọng ngắn lặp lại như nhạc cụ, đó chính là vocal chop.

---

## 9. Âm nhạc cơ bản (Music Theory Basics)

| Thuật ngữ | Nghĩa |
|---|---|
| **Giọng / tông (Key)** | "Nhà" của bài, ví dụ F major (Fa trưởng), A minor (La thứ). Trống Cơm bản Nguyễn Lan Hương: **F major** |
| **Trưởng / thứ (Major / Minor)** | Trưởng nghe sáng, vui; thứ nghe buồn, tối |
| **Thang âm (Scale)** | Tập các nốt bài dùng |
| **Ngũ cung (Pentatonic scale)** | Thang 5 nốt, rất phổ biến trong dân ca Việt. Ví dụ F – G – A – C – D |
| **Hợp âm (Chord)** | Nhiều nốt chơi cùng lúc |
| **Sus / add9 / 6 / m7** | Loại hợp âm "mở", không chỏi với ngũ cung (xem [bob-vu-signature-sound.md](bob-vu-signature-sound.md)) |
| **Quãng 5 (Fifth / Power chord)** | Hai nốt cách nhau 5 bậc, ví dụ F + C. Nghe cổ, mênh mông |
| **Dịch giọng (Transpose)** | Dời cả bài lên hoặc xuống, tính bằng nửa cung (semitones) |
| **Cao độ (Pitch)** | Nốt cao hay thấp |

## 10. Thuật ngữ khác hay gặp

| Thuật ngữ | Nghĩa |
|---|---|
| **Stem** (tách stem) | File riêng của từng phần: vocal, drums, bass, nhạc cụ. Có thể tách từ bài đã trộn bằng AI (UVR, demucs) |
| **Sample** | Một mẩu âm thanh lấy để dùng lại (ví dụ một tiếng trống cơm thật) |
| **Loop** | Một đoạn ngắn lặp đi lặp lại |
| **Velocity** | Độ mạnh của một nốt MIDI (0–127) |
| **Quantize** | Tự động căn nốt vào đúng lưới nhịp |
| **Warp / Flex Time** | Kéo giãn audio để khớp tempo hoặc lưới |
| **Key lock / Master Tempo** | Giữ nguyên cao độ khi đổi tempo (trên Rekordbox/VirtualDJ) |
| **Export / Bounce** | Xuất bài từ DAW ra file WAV/MP3 |
| **WAV / MP3** | WAV = chất lượng gốc, file nặng. MP3 = nén, file nhẹ, mất một chút chất lượng |
| **Pad** | Tiếng nền ngân dài, êm (strings, synth pad) |
| **Lead** | Giai điệu chính nổi bật (sáo trúc, đàn bầu, synth) |
| **Pluck** | Tiếng gảy ngắn (đàn tranh, synth pluck) |
| **Riser / Sweep** | Hiệu ứng tiếng "vút" lên trước drop |
| **Sidechain** | Kỹ thuật làm bass/pad "nhún" xuống mỗi khi kick đánh, để kick nổi rõ |
