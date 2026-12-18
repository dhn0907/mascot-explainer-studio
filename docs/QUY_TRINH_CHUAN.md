# QUY TRÌNH CHUẨN SẢN XUẤT VIDEO NGẮN — v3.8 *(~15–20 phút/tập · 0 đồng)*

> **Triết lý vận hành:** Tách biệt **Làm (Maker)** ↔ **Soi (Checker)**, khóa cứng kỹ thuật/âm thanh/nhận diện bằng code, nhưng giữ **linh hoạt sáng tạo** ở kịch bản. Mọi tài liệu tham khảo ([WINNING_STRUCTURES.md](WINNING_STRUCTURES.md), [VIRAL_HOOKS_AND_HUMANIZER.md](VIRAL_HOOKS_AND_HUMANIZER.md)) **chỉ để học tư duy và gợi mở — KHÔNG rập khuôn máy móc**, mỗi video phải tùy biến (custom) theo chủ đề riêng.

---

## Cài đặt lần đầu (1 lệnh)
```bash
python3 scripts/setup_tools.py
```
Lệnh này kiểm tra `ffmpeg`, `ffprobe`, `node`, `npm`, `librosa`, `numpy`, `Pillow`, `vieneu` và tự tải **4 bộ nghiên cứu/kịch bản** (`last30days`, `youtube-research-skills`, `humanizer`, và 4 mẫu nén ý `fabric`) vào `./tools/`.
*(Lưu ý: `Rhubarb Lip Sync` **KHÔNG còn dùng** từ v3.8 — đã thay bằng đo sóng âm tiếng Việt `librosa RMS`.)*

---

## 6 Bước Sản Xuất & 3 Cổng Duyệt

### Bước 1 — Săn chủ đề nóng & Kiểm chứng nguồn thật *(~2–3 phút)*
- **Làm gì:**
  - Chọn 1 chủ đề đang nóng *(ưu tiên **Trend Sống** đang tăng tốc hôm nay; săn clip đột biến từ **kênh nhỏ `< 50K` follower** để chắc chắn chính cách kể gánh view)*.
  - Khóa rõ nhãn mục tiêu: **`Reach`** *(kéo người xem mới)* hoặc **`Depth`** *(giữ fan / chuyển đổi)*.
  - Tra **bằng chứng/số liệu/văn bản thật** *(không đoán mò; nếu buộc phải đưa giả thuyết phải gắn nhãn rõ)*.
  - Đọc `anti_repetition_log.json` để **không lặp** kiểu Hook, chuỗi bố cục hay dáng linh vật của 5 tập gần nhất.
- **Công cụ dùng:** `EnrichLabs Virality` · `./tools/last30days` · `./tools/youtube-research-skills` (`TubeLabHQ`) · tìm kiếm web xác minh nguồn · [docs/WINNING_STRUCTURES.md](WINNING_STRUCTURES.md) *(5 khung xương triệu view — chỉ tham khảo nhịp điệu)*.

### Bước 2 — Viết 3 kịch bản & Chấm điểm mù *(~3–5 phút)*
- **Làm gì:**
  1. Tham khảo [docs/VIRAL_HOOKS_AND_HUMANIZER.md](VIRAL_HOOKS_AND_HUMANIZER.md) *(khung 5 dòng `Before → Break → Climb → Turn → Land`, bài test `"NHƯNG / BỞI VẬY"`, cầu trượt, ngôn ngữ dễ hiểu)* để viết **3 góc kịch bản khác hẳn nhau** (`145–175 từ`, tách sẵn từng nhịp ngắn **`7–12 từ/câu`** để thu giọng đều, không bị gấp).
  2. Chạy máy đo tự động: `python3 scripts/script_lint.py <file_kich_ban.txt>` *(kiểm tổng số từ, câu dài `> 22 từ`, từ sáo mùi AI)*.
  3. **Cổng `C0` (Soát logic & số liệu):** 1 agent độc lập với người viết soát riêng phép tính, điều kiện luật và tính chính xác của số liệu trước khi thu giọng.
  4. **Chấm điểm mù (Blind Judge):** Agent độc lập chấm cả 3 bản theo **6 cổng `ĐẠT / LOẠI`**, chọn **1 bản Vô địch (`≥ 85/100`)** + 1 dòng tiêu đề màn hình `0:00` **không lặp nguyên văn lời thoại**.
- **Công cụ dùng:** `scripts/script_lint.py` · `./tools/humanizer` · `./tools/fabric-patterns` *(chỉ dùng khi cần nén bài dài)*.
- **🔶 Cổng Duyệt 1:** Người duyệt xem **1 bản kịch bản Vô địch + bảng phân cảnh & dáng linh vật**.

### Bước 3 — Chuẩn bị hình ảnh, biểu đồ & âm thanh *(~3 phút)*
- **Hình ảnh & Bố cục *(viết vào `episodes/<ep_id>/episode.json`)*:**
  - *Khái niệm trừu tượng (thuế, luật, tiền, hoàn trả, quy trình):* **KHÔNG nhồi ảnh chụp stock.** Dùng **Biểu đồ cột vọt ngưỡng (`bar_threshold`)**, **Bảng tính UI (`calcCard`)**, **Thẻ icon (`split_compare`)**.
  - *Đồ vật/địa điểm cụ thể (cửa hàng, kho hàng, sách luật, heo đất):* Dùng ảnh chụp thật hoặc ảnh minh họa riêng theo **4 bước lọc chọn ảnh chuẩn**:
    1. Chạy `fetch_media.py ... --limit 4 --grid` → máy **tự chấm độ nét & độ hợp tông màu kem**, gắn nhãn `[MO]` cho ảnh mờ, tự xếp hạng và ghép thành **lưới ứng viên `contact_sheet.jpg` đánh số `#1–#4`**.
    2. Mở xem trực tiếp `contact_sheet.jpg` bằng mắt *(0% hình người, 0% watermark, 0% chữ tiếng Anh thừa, tên file 100% ASCII, **cấm dùng 1 ảnh `≥ 2 lần`/tập**)*.
    3. **Soi mù "5 từ" (Bài test Che Chữ):** 1 agent độc lập **KHÔNG cho đọc tiêu đề cảnh** nhìn riêng tấm ảnh đã chọn và mô tả trong **≤ 5 từ** nó đang nói về cái gì *(không khớp ý cảnh → loại ngay!)*.
    4. **Phiếu chọn 3 dòng:** Ghi rõ *(a) Chọn tấm nào · (b) Vì sao thắng · (c) Vì sao loại 3 tấm còn lại* *(chống chọn đại tấm `#1`)*.
  - *Logo thương hiệu:* Tải SVG chuẩn bằng `scripts/fetch_logo.py` *(logo tối trên thẻ đen tự lót **ô trắng bo góc**; logo ngang không lặp tên bên cạnh)*.
  - *Linh vật:* Dùng trực tiếp bộ **24 ảnh gốc (`12/12` cặp đóng/mở vẽ tay thật, khớp tọa độ `0 pixel`)** trong `remotion-app/public/mascot/`. **KHÔNG** dùng script cắt-dán vá mỏ.
- **Giọng đọc, Nhép mỏ & Nhạc nền (`python3 scripts/build_audio.py <episode.json>`):**
  - **Thu từng câu ngắn trong 1 phiên duy nhất:** `VieNeu-TTS` đọc **từng câu ngắn `7–12 từ`** có `pauseAfter` (`0.15–0.25s`), giữ **1 tốc độ phẳng duy nhất (`0.97×–0.99×`)** cho cả bài. **CẤM** ném nguyên 170 từ dính liền đọc 1 hơi, **CẤM** ghép chắp vá nhiều phiên thu khác ngày, **CẤM** bẻ `atempo` khác nhau cho từng câu, **CẤM** chạy `silenceremove`.
  - *(Tùy chọn cho máy mạnh như Mac M4:)* Đọc mỗi câu 3 bản rồi dùng Whisper chép lời tự động chọn bản phát âm đúng 100% mọi chữ *(vẫn giữ cùng 1 tốc độ phẳng `0.97×–0.99×`)*.
  - **Đóng/mở mỏ:** `build_audio.py` tự đo sóng âm tiếng Việt `librosa RMS` từng khung hình (`1/30s`) → xuất `lipsync.json` *(nghỉ → khép im; đang nói → đóng mở đều theo nhịp giọng, cấm đơ mở `> 0.20s`)*.
  - **Nhạc nền:** **Chỉ chọn từ tủ 5 bài đã duyệt theo tâm trạng — 100% miễn phí & KHÔNG cần ghi tên tác giả** *(Pixabay / Openverse `CC0`, xem `remotion-app/public/bgm/README_MOODS.md`: Ấm áp · Nhẹ nhàng · Nghiêm túc · Tươi sáng · Hiện đại)*, cấm AI tự chọn nhạc lạ hoặc nhạc `CC-BY`.

### Bước 4 — Duyệt Ảnh Tĩnh + 1 file MP3 *(~15–60 giây · Tiết kiệm render)*
- **Làm gì:** **KHÔNG render vội cả video Full HD.** Xuất nhanh vài khung **ảnh tĩnh** của các cảnh mới (`npx remotion still` hoặc cờ `--stills`) + **1 file MP3** giọng trộn sẵn nhạc nền **20% (`-14 dB` dưới RMS voice)** để kiểm tra hình & nghe giọng/nhạc trước.
- **🔶 Cổng Duyệt 2:** Người duyệt xem ảnh tĩnh + nghe MP3. *(Mọi chỉnh sửa chữ, bố cục hay âm thanh làm ở bước này chỉ mất vài giây.)*

### Bước 5 — Dựng Full HD & Kiểm duyệt tự động *(~3–6 phút)*
- **Làm gì:** Chạy đúng 1 lệnh:
  ```bash
  python3 scripts/build_episode.py episodes/<ep_id>/episode.json --skip-tts --concurrency=2
  ```
  1. **Remotion** dựng `1080×1920, 30fps` với **font `Be Vietnam Pro` offline** (`public/fonts/`), CSS **`textWrap: 'balance'`** *(chống rớt 1 từ lẻ)*, xoay **6 kiểu chuyển cảnh** không trùng liền kề, **19 tiếng động SFX CC0** không lặp liên tiếp, **nhịp ảnh hiện dần dần tự nhiên**.
  2. **FFmpeg** cân nhạc nền đúng **20% giọng đọc (`-14 dB` dưới RMS, giữ đều KHÔNG tự nén nhỏ, lọc ấm `lowpass=2800Hz` & `-3.5 dB @ 1800Hz`)**, chuẩn âm lượng **`-14.5 LUFS`**, đỉnh **`-2.0 dBFS`**, chuẩn màu **`yuv420p (tv, bt709)`** đủ 3 thẻ.
  3. **`scripts/run_qa.py`** xuất lưới 9 khung + cận cảnh 1:1 + dải nhép mỏ 2s và **tự động báo `FAIL`** nếu: trùng ảnh (`≥ 2 lần`), mỏ đơ mở `> 0.28s`, cặp mỏ hỏng (`< 350 px`), hoặc dùng dáng `curious` `?` trên câu khẳng định.
  4. **Giữ gọn 6 cổng `ĐẠT / LOẠI`** *(tránh đẻ ra ~20 cổng gây tốn 30–40 phút/tập)*.
- **🔶 Cổng Duyệt 3:** Người duyệt xem MP4 Final + lưới 9 khung → bấm **Chốt**.

### Bước 6 — Lưu kho, Đăng kênh & Đọc số sau 48 giờ *(~1–2 phút)*
- Chuyển bản Final + kịch bản + `episode.json` + lưới QC sang thư mục chốt.
- Viết sẵn tiêu đề, caption, hashtag & bình luận ghim; ghi 1 dòng vào `anti_repetition_log.json`.
- Sau **48 giờ đăng**, soi **Bảng chẩn đoán 6 dòng**:
  - Ít view → sửa **Hook 2 giây đầu**
  - Ít like → **ý tưởng yếu**
  - Ít comment → **thiếu cảm xúc / câu hỏi gợi tranh luận**
  - Thời gian xem thấp → **nhịp dựng chậm**
  - Ít share → **chưa đủ gần gũi**
  - Ít save → **thiếu giá trị / mẹo dùng ngay**

---

## Nguyên tắc dùng "tủ đồ nghề" *(tránh phình quy trình)*
- **Dùng hằng ngày (mọi tập):** `EnrichLabs` · `last30days` · `TubeLabHQ` · `WINNING_STRUCTURES.md` · `script_lint.py` · `humanizer` · `fetch_logo.py` · `librosa RMS` · `Remotion` · `run_qa.py`.
- **Chỉ lôi ra khi cần:** `GSAP` · `Rough.js` · `tegaki` · `fabric` *(nén bài dài)* · `video-shotcraft` / `cinetic` *(khi muốn sáng tạo 1 hiệu ứng mới hoàn toàn mà `MascotExplainer.tsx` chưa có)*.
