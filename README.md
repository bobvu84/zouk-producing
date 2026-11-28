# zouk-producing — DJ Bob Vu × Suno

Học cách các DJ Brazilian Zouk (DJ Auler, DJ Raffro, DJ Kakah, iNFinitY Z) làm nhạc, rút ra "style DNA" bằng số liệu audio, rồi biến thành prompt Suno để tạo nhạc Zouk theo phong cách riêng của **DJ Bob Vu**.

## Cách tiếp cận

1. **Đo, không đoán** — `tools/analyze.py` đo từng bài tham khảo: BPM, key, loudness (LUFS), cân bằng phổ (sub / bass / mid / high), pattern kick–snare–hat trên lưới 16 nốt, và bản đồ năng lượng mỗi 8 bar (intro / drop / breakdown).
2. **Dịch số liệu thành ngôn ngữ Suno** — mỗi bài có một file prompt: *Style of Music*, *Exclude Styles*, *Lyrics/Structure* (meta tags) và settings gợi ý.
3. **So sánh phong cách** — [analysis-results/00-style-dna.md](analysis-results/00-style-dna.md) đặt 4 DJ cạnh nhau để thấy điểm khác biệt có thể đo được.
4. **Blend thành style Bob Vu** — [analysis-results/bob-vu-style/](analysis-results/bob-vu-style/) chứa các công thức kết hợp, kèm bảng log để lặp lại: generate → nghe → ghi lại → chỉnh.
5. **Remix nhạc Việt** (hướng dài hạn: dân ca, cổ truyền, quan họ, V-pop 8x) — [docs/vietnamese-remix-guide.md](docs/vietnamese-remix-guide.md): nhịp nào hợp zouk, bảng quy đổi tempo, half-time, xử lý nhịp tự do, cách làm trên Rekordbox / VirtualDJ / DAW, bản quyền, template Suno cho bolero / ballad 8x / dân ca / cổ truyền.
6. **Âm sắc chữ ký Bob Vu** — [docs/bob-vu-signature-sound.md](docs/bob-vu-signature-sound.md): hòa âm theo ngũ cung (hợp âm sus/add9/m7, bass drone), vai trò đàn bầu / sáo trúc / đàn tranh trong bản zouk, mood "Dark" và "Bright".
7. **Bài Việt đầu tiên: Trống Cơm (quan họ)** — [analysis-results/vietnamese/01-trong-com.md](analysis-results/vietnamese/01-trong-com.md).
8. **Phát hành và kiếm tiền** — [docs/publishing-and-monetization.md](docs/publishing-and-monetization.md): hai lớp bản quyền, Suno hát lại tránh được gì, lộ trình lên Spotify/YouTube.
9. **File MIDI nền cho GarageBand** — [docs/midi-guide.md](docs/midi-guide.md), tạo bằng `tools/make_midi.py` (trống zouk 3-3-2, trống cơm, bass, pad ngũ cung; 72–76 BPM).
10. **Tutorial thuật ngữ sản xuất nhạc** — [docs/producing-glossary.md](docs/producing-glossary.md): tempo, time signature, groove, track, 808, sub, master, LUFS, limiter, vocal chop… (tiếng Việt kèm English term).

## Kiến thức cốt lõi về Zouk (rút từ phân tích)
- Nhịp **4/4**, tempo **72–76 BPM** (vùng an toàn trên sàn nhảy; 78–82 chỉ thỉnh thoảng), groove 16th chia **3-3-2**.
- Nhịp gốc dễ chuyển: 4/4 > 2/4 > 6/8, 12/8 > 3/4. Nhịp tự do (quan họ, hò, ru) dùng làm sample a cappella hoặc warp vào lưới.
- Tempo gốc 150–180 → **half-time** (giữ nguyên giọng hát, chỉ viết lại trống để cảm giác ở ~80). 60–75 → tăng nhẹ. 100–140 là vùng khó.

> Mục tiêu của các prompt từng bài là **học kỹ thuật** (cấu trúc, âm sắc, groove), không phải sao chép bài. Suno chặn tên nghệ sĩ và lời có bản quyền, nên prompt chỉ mô tả âm thanh; phần lời bạn tự viết.

## Cấu trúc thư mục

```
zouk-training-set/          # mp3 tham khảo, chia theo phong cách (KHÔNG commit — có bản quyền)
  auler-style/  raffro-style/  kakah-style/  infinityzouk-style/
analysis-results/
  00-style-dna.md           # bảng so sánh + chân dung từng phong cách
  features/*.json           # số liệu thô do analyze.py sinh ra
  auler/ raffro/ kakah/ infinityzouk/   # prompt Suno cho từng bài
  bob-vu-style/             # công thức blend cho DJ Bob Vu + log thử nghiệm
tools/analyze.py            # script phân tích audio
tools/make_midi.py          # tạo file MIDI nền zouk (không cần cài thư viện)
midi/                       # file MIDI đã tạo
docs/                       # hướng dẫn: remix nhạc Việt, signature sound, MIDI, phát hành
```

## Chạy phân tích

Cần `ffmpeg` (`brew install ffmpeg`) và Python 3.9+.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python tools/analyze.py zouk-training-set analysis-results/features
```

Thêm bài mới: thả mp3 vào `zouk-training-set/<dj>-style/`, chạy lại lệnh trên, rồi nhờ Claude viết file prompt cho bài đó (xem [CLAUDE.md](CLAUDE.md)).

## Dùng prompt trong Suno

1. Mở **Custom mode**.
2. Dán khối *Style of Music* vào ô Style; khối *Exclude Styles* vào ô Exclude (nếu có).
3. Dán khối *Lyrics / Structure* vào ô Lyrics — thay `(lyrics)` bằng lời của bạn, hoặc bật **Instrumental**.
4. Generate nhiều lần, chọn bản tốt nhất, dùng **Extend** nếu cần bài dài hơn.
5. Ghi kết quả vào bảng log trong `bob-vu-style/README.md`.

## Giới hạn

- Số liệu được đo từ waveform, không phải nghe bằng tai: nhạc cụ, giọng hát và mood trong prompt là **diễn giải** từ số liệu, tên bài và tag ID3. Luôn đối chiếu bằng tai.
- Tempo của 3 bài bị nhập nhằng giữa ~75 và ~99 BPM (tỉ lệ 4:3 do nhịp 3-3-2), đã đánh dấu ⚠. Hãy tap tempo để chốt.
- Phát hiện key chính xác khoảng 70–80%; key confidence < 0.5 thì nên kiểm tra lại.
