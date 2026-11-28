# zouk-producing — DJ Bob Vu × Suno

Học cách các DJ Brazilian Zouk (DJ Auler, DJ Raffro, DJ Kakah, iNFinitY Z) làm nhạc, rút ra "style DNA" bằng số liệu audio, rồi biến thành prompt Suno để tạo nhạc Zouk theo phong cách riêng của **DJ Bob Vu**.

## Cách tiếp cận

1. **Đo, không đoán** — `tools/analyze.py` đo từng bài tham khảo: BPM, key, loudness (LUFS), cân bằng phổ (sub / bass / mid / high), pattern kick–snare–hat trên lưới 16 nốt, và bản đồ năng lượng mỗi 8 bar (intro / drop / breakdown).
2. **Dịch số liệu thành ngôn ngữ Suno** — mỗi bài có một file prompt: *Style of Music*, *Exclude Styles*, *Lyrics/Structure* (meta tags) và settings gợi ý.
3. **So sánh phong cách** — [analysis-results/00-style-dna.md](analysis-results/00-style-dna.md) đặt 4 DJ cạnh nhau để thấy điểm khác biệt có thể đo được.
4. **Blend thành style Bob Vu** — [analysis-results/bob-vu-style/](analysis-results/bob-vu-style/) chứa các công thức kết hợp, kèm bảng log để lặp lại: generate → nghe → ghi lại → chỉnh.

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
