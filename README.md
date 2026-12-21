# Mascot Explainer Studio — Hệ Thống Sản Xuất Video Kiến Thức 9:16 Hàng Loạt (0 Đồng · CPU)

> **Biến 1 file kịch bản `episode.json` thành video dọc 9:16 (TikTok / Facebook Reels / YouTube Shorts) chuẩn phát sóng:**
> - **Bố cục 3 tầng chuẩn Facebook Reels:** Trống thoáng 15% trên cùng · Cụm thẻ xếp tầng 3 lớp giữa vùng vàng · Phụ đề không khung tô màu từ khóa · Linh vật vẽ tay 2D đứng thấp phía dưới.
> - **Linh vật nhép mỏ thật từng âm tiết tiếng Việt:** Dùng **`librosa RMS`** đo sóng âm từng khung hình `1/30s` để đóng–mở mỏ vẽ tay *(bỏ `Rhubarb Lip Sync` từ v3.8; kèm sẵn bộ 12 dáng = 24 ảnh **Cú Học Giả Luật Sư** vẽ tay khớp tọa độ 0px)*.
> - **Âm thanh phòng thu khóa cứng:** Giọng đọc tiếng Việt (`VieNeu-TTS`) + nhạc nền giữ đều **`= 20%` âm lượng giọng đọc** *(cắt dải chói trên `2.8 kHz`, không bị lẫn giọng)* + hiệu ứng tiếng động CC0 + chuẩn màu **`bt709`** & độ to **`-14.5 LUFS`**.
> - **Thiết kế sẵn cho AI Agent tiếp nhận 100%:** Chỉ cần đưa repo này cho bất kỳ AI nào (Claude Code, Cursor, Antigravity, Codex...), AI đọc `AGENTS.md` + `SKILL.md` là tự vận hành trơn tru cả 6 khâu.

---

## 1. Kiến trúc thư mục

```text
mascot-explainer-studio/
├── AGENTS.md                  # Sổ tay vận hành 6 khâu (Maker ↔ Checker) cho AI
├── SKILL.md                   # Kỹ năng chuẩn để mọi AI Agent tiếp nhận 100%
├── docs/
│   ├── QUY_TRINH_TONG_HOP_TAT_CA.md # Bảng 1 trang: 6 bước + repo + công cụ + tài liệu
│   ├── QUY_TRINH_CHUAN.md           # Quy trình chuẩn v3.8 (6 bước, 3 cổng duyệt)
│   ├── KHO_HIEU_UNG_DUYET.md        # 16 hiệu ứng đã duyệt + danh sách loại + bộ màu thương hiệu
│   ├── PRODUCTION_RULES.md          # 10 luật cứng về tỷ lệ khung, bảng màu, âm thanh 20%, QA 1:1
│   ├── DECISION_MATRIX.md           # Ma trận 6 tiêu chuẩn chọn kịch bản, ảnh, nhạc, SFX (kèm nhắc pháp lý)
│   ├── VIRAL_HOOKS_AND_HUMANIZER.md # 10 nhóm công thức Hook 3s & luật khử mùi văn AI tiếng Việt
│   └── CUSTOM_MASCOT_GUIDE.md       # Hướng dẫn 3 bước thay linh vật mới (từ 1 tấm ảnh 2x3)
├── scripts/
│   ├── setup_tools.py               # Kiểm tra môi trường & tự tải 4 bộ skill nghiên cứu/viết kịch bản
│   ├── script_lint.py               # Máy đo kịch bản tiếng Việt (100 điểm, chống mùi văn AI)
│   ├── fetch_media.py               # Săn ảnh miễn phí Pixabay / Openverse CC0 (tự chấm nét & ghép lưới)
│   ├── fetch_logo.py                # Tải logo thương hiệu & icon SVG nét căng (svgl / lobe-icons / iconify)
│   ├── prepare_mascot.py            # Cắt ảnh 2x3 -> dáng tách nền khi đổi linh vật mới
│   ├── build_audio.py               # Tạo giọng VieNeu-TTS + timings.json + librosa RMS lipsync + beats
│   ├── build_episode.py             # LỆNH 1 CHẠM: chạy toàn bộ từ episode.json -> MP4 Final + QC Sheets
│   └── run_qa.py                    # Xuất lưới 9 khung hình + ảnh zoom 1:1 mặt linh vật + đo FFprobe
├── episodes/
│   └── ep01_ecom_4_pillars/
│       └── episode.json       # Tập mẫu hoàn chỉnh (sao chép file này để làm Tập 02, 03...100)
└── remotion-app/              # Template Remotion đọc 100% dữ liệu từ episode.json
```

---

## 2. Cài đặt nhanh (5 phút, chạy 0 đồng trên laptop CPU)

**Yêu cầu:** Python `3.10–3.12`, Node.js `20+`, và `ffmpeg` trong PATH.

```bash
# 1. Cài thư viện Python
pip install -r requirements.txt

# 2. Kiểm tra môi trường & tải 4 bộ skill nghiên cứu/kịch bản (KHÔNG cần Rhubarb)
python scripts/setup_tools.py

# 3. Cài thư viện Remotion
cd remotion-app
npm install
cd ..
```

---

## 3. Sản xuất video hàng loạt chỉ bằng 1 lệnh

```bash
# Bước 1: Sao chép tập mẫu và sửa nội dung/kịch bản trong episode.json
# Bước 2: Chạy bản NHÁP NHANH (~35 giây) để duyệt bố cục, nhép mỏ & nhịp hiệu ứng
python scripts/build_episode.py episodes/ep01_ecom_4_pillars/episode.json --preview

# Bước 3: Chỉ chỉnh lại âm lượng nhạc nền (2 giây, KHÔNG render lại hình!)
python scripts/build_episode.py episodes/ep01_ecom_4_pillars/episode.json --skip-tts --audio-only

# Bước 4: Xuất bản FINAL Full HD (1080x1920, 30fps, bt709, -14.5 LUFS, nhạc đều 20%)
python scripts/build_episode.py episodes/ep01_ecom_4_pillars/episode.json --skip-tts
```

Thành phẩm xuất ra tại `outputs/<episode_id>/`:
- `<episode_id>-FINAL.mp4` — File MP4 chuẩn `1080×1920`, đủ 3 thẻ màu `bt709`, âm thanh `-14.5 LUFS`, nhạc nền đều 20%.
- `qc_sheet_9grid.jpg` — Lưới 9 khung hình toàn cảnh để duyệt nhanh.
- `qc_closeup_1x1.jpg` — Ảnh phóng to 1:1 mặt linh vật & bảng chữ để soi lỗi vi mô.
- `qc_lipsync_strip_2s.jpg` — Dải 8 khung liên tiếp trong 2 giây xác nhận mỏ đóng–mở đúng âm tiết.

---

## 4. Dành cho AI Agent khác tiếp nhận
Nếu bạn gửi repo này cho một AI khác, chỉ cần nhắn 1 câu:
> *"Hãy đọc `AGENTS.md`, `SKILL.md` và `docs/PRODUCTION_RULES.md`, sau đó sản xuất 1 video mới về chủ đề `[CHỦ ĐỀ CỦA BẠN]` theo đúng chuẩn của repo này."*
