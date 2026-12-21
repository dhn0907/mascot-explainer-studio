# 10 LUẬT CỨNG SẢN XUẤT — MASCOT EXPLAINER STUDIO

Mọi tập video xuất từ xưởng đều **BẮT BUỘC tuân thủ cứng 10 thông số đã kiểm chứng thực tế** dưới đây:

1. **Tỷ lệ dọc chuẩn Facebook Reels / TikTok (`1080×1920`, 30 fps):**
   - `0% → 15%` trên cùng (`0–285px`): **Trống thoáng hoàn toàn** (nền giấy kem ô ly `#F5F1E8`, lưới mảnh `44×44px`). **KHÔNG** đổi sang nền đen toàn màn hình.
   - `15% → 54.5%` (`285–1045px`): Cụm thẻ nội dung xếp tầng từ trên xuống (`justify-content: flex-start`), viền & chữ chính dùng mực đen **`#18181B`**. Toàn bộ số đề mục (`01, 02, 03, 04`) bắt buộc dùng **1 màu nhấn duy nhất đỏ đất `#E0532C`** (không dùng nhiều màu khác nhau cho từng số).
   - `55.5% → 63%` (`1065–1210px`): Phụ đề 1–2 dòng **không khung**, chữ mực đen đậm **`#18181B`** `44px`, tô màu nhấn đỏ đất **`#E0532C`** (hoặc vàng nhấn sáng rõ khi nền thẻ tối) đúng 1–2 từ khóa nhấn, có crossfade 4 khung khi đổi câu.
   - `64% → 93%` (`1230–1780px`): Linh vật vẽ tay 2D (cao `~525px`) đứng thấp phía dưới.

2. **Luật 0.4 giây (Chống trống màn hình):**
   - Lớp thẻ thứ nhất bật ở `0.0s`, lớp thẻ thứ 2 bật ở `0.35–0.45s`, lớp thẻ thứ 3 bật ở `0.8–1.0s`. Tuyệt đối không để màn hình trống quá `0.5 giây`.

3. **Chuyển động bắt mắt (Không hiện cứng cả cụm):**
   - Số liệu quan trọng dùng **Number Counter** chạy động (`0 → 200`, `♥ 0 → 1.500`).
   - Nút đối đầu **`VS`** giáng mạnh kèm rung camera nhẹ (`±7px` trong 8 khung).
   - Các bước tuần tự (`1 · 2 · 3 · 4`) hiện mờ sẵn cả hàng từ đầu (`opacity: 0.34`) rồi sáng nảy lần lượt từng ô theo lời đọc (cấm để khuyết ô lệch hàng).
   - Cảnh kết có ô bình luận gõ từng ký tự thật + con trỏ cam nhấp nháy + nút `GỬI` nhấn lún + dải `+ FOLLOW`.

4. **Đóng/mở mỏ thật bằng sóng âm tiếng Việt `librosa RMS` (Cấm dán hình giả & bỏ `Rhubarb` tiếng Anh):**
   - `Rhubarb Lip Sync` chỉ tối ưu cho tiếng Anh nên đọc tiếng Việt dễ bị đơ mở/khép giữa câu. Từ **v3.8**, `build_audio.py` đo trực tiếp độ to RMS từng khung hình (`1/30s`) của giọng đọc tiếng Việt: **nghỉ → khép im; đang nói → tự đóng mở đều theo nhịp giọng, cấm đơ mở quá `0.20s`**.
   - **Kho linh vật `12/12` gốc (`public/mascot/`):** Toàn bộ 24 file `_closed.png` / `_open.png` đều là nét vẽ tay thật khớp tọa độ `0 pixel` (tạo bằng chỉnh sửa ảnh trực tiếp từ tờ gốc + `matchTemplate`), **không** dùng script cắt-dán vá mỏ.

5. **Biểu cảm khớp 100% ngữ cảnh câu nói:**
   - CẤM đặt dáng `?` (`curious`) trên câu khẳng định. Chỉ dùng `curious` cho câu hỏi thật sự.

6. **Ảnh minh họa 100% đúng nghĩa & sạch chữ tiếng Anh:**
   - 0% hình người, 0% watermark, 0% chữ tiếng Anh thừa (`FOR LEASE`, `Tax Withholding`...).
   - Ảnh điện thoại/giao diện dùng `objectFit: 'contain'` trên nền đồng tông để không bao giờ cắt mất nút bấm hay đầu/đáy điện thoại.
   - Logo thương hiệu ngang (như Shopee) hiển thị đúng tỷ lệ ngang (`height: 42px; width: auto`), không lặp lại tên thương hiệu bên cạnh.

7. **Luật Âm lượng Nhạc nền Cứng (`= 20%` giọng đọc):**
   - Đo RMS thực tế của giọng đọc và nhạc gốc. Cân nhạc nền thấp hơn giọng đọc đúng **`-14 dB` (`= 20%`)**, **giữ đều xuyên suốt, KHÔNG tự nén nhỏ khi nói**.
   - Lọc ấm chống chói cho nhạc nền: `lowpass=f=2800` + `equalizer=f=1800:t=q:w=1.2:g=-3.5` để nhạc êm tai, không bao giờ chói hay lẫn vào giọng đọc.

8. **Giọng đọc `VieNeu-TTS` (hoặc giọng thu thật):**
   - **Thu từng câu ngắn trong 1 phiên duy nhất:** Chạy `build_audio.py` tách kịch bản thành **từng câu ngắn `7–12 từ`** có khoảng nghỉ `pauseAfter` (`0.15–0.25s`), giữ **1 tốc độ phẳng duy nhất (`0.97×–0.99×`)** cho cả bài. **CẤM** ghép chắp vá nhiều phiên thu khác ngày, **CẤM** bẻ `atempo` khác nhau cho từng câu, và **KHÔNG** ném nguyên 170 từ dính liền đọc 1 hơi!
   - 48 kHz stereo, **CẤM dùng `silenceremove`** (tránh mất âm cuối tiếng Việt).
   - *(Tùy chọn cho máy mạnh như Mac M4:)* Đọc mỗi câu 3 bản rồi dùng Whisper chép lời tự động chọn bản phát âm đúng 100% mọi chữ.

9. **Đóng gói phát sóng chuẩn mạng xã hội (`FFmpeg`):**
   - Đủ cả 3 thẻ màu **`yuv420p (tv, bt709)`** (`color_space=bt709`, `color_primaries=bt709`, `color_transfer=bt709`).
   - Âm lượng tổng: **`-14.5 LUFS`**, đỉnh **`-2.0 dBFS`**, `AAC 192k 48kHz`, `+faststart`.

10. **Kiểm duyệt 2 lớp + 6 cổng nhị phân `PASS/FAIL` (`scripts/run_qa.py`):**
    - **Cổng `C0` (Trước khi duyệt kịch bản):** 1 agent độc lập soát riêng **logic & số liệu/luật** (chống lỗi tính sai trước khi thu giọng).
    - **Kho nghiên cứu & kịch bản (`python scripts/setup_tools.py`):** Tự động tải 4 bộ hỗ trợ Bước 1–2 (`last30days`, `TubeLabHQ`, `humanizer`, và 4 mẫu nén ý `fabric`) vào `./tools/`. Kết hợp tham khảo [docs/WINNING_STRUCTURES.md](WINNING_STRUCTURES.md) *(5 khung xương video triệu view thật — **chỉ tham khảo nhịp điệu, không chép nội dung**)*.
    - **Nguyên tắc dùng "tủ đồ nghề":** Chạy hằng ngày đúng bộ lõi (`EnrichLabs`, `last30days`, `TubeLabHQ`, `script_lint.py`, `humanizer`, `fetch_logo.py`, `librosa RMS`, `Remotion`, `run_qa.py`). Các công cụ nâng cao (`GSAP`, `Rough.js`, `fabric`...) **chỉ lôi ra khi cần** để giữ gọn ~15 phút/tập.
    - **Duyệt ảnh tĩnh + MP3 trước khi render MP4:** Xuất vài khung ảnh tĩnh bằng `remotion still` + 1 file MP3 trộn nhạc để duyệt trước khi chạy render Full HD đúng 1 lần.
    - **Khái niệm trừu tượng không nhồi ảnh stock:** Số liệu/luật/thuế/hoàn tiền dùng **Biểu đồ cột (`bar_threshold`) · Bảng tính UI (`calcCard`) · Thẻ icon (`split_compare`)**; chỉ dùng ảnh chụp cho đồ vật cụ thể (qua **bài test Che Chữ** — che tiêu đề vẫn đoán đúng nghĩa).
    - **Font & Cân dòng:** Dùng trọn bộ **`Be Vietnam Pro` offline** (`public/fonts/`) + CSS **`textWrap: 'balance'`** trên mọi tiêu đề/phụ đề/mô tả (0 rớt 1 từ lẻ). Logo tối trên thẻ đen tự lót **ô trắng bo góc**.
    - Bắt buộc soi bằng mắt cả **lưới 9 khung (`qc_sheet_9grid.jpg`)** VÀ **ảnh zoom cận cảnh 1:1 mặt linh vật & bảng chữ (`qc_closeup_1x1.jpg`)** trước khi bàn giao.
    - Chốt chặn tự động (`run_qa.py`): tự động báo `FAIL` nếu **trùng ảnh (`≥ 2 lần`)**, **mỏ đơ mở `> 0.28s`**, **cặp mỏ hỏng (`< 350 px`)**, hoặc **dùng dáng `curious` `?` trên câu khẳng định**.
