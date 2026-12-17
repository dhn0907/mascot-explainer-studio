# Hướng Dẫn 3 Bước Thay Linh Vật Mới Bất Kỳ

Repo đã đóng gói sẵn bộ **6 dáng Cú Học Giả Luật Sư** tại `remotion-app/public/mascot/`. Nếu muốn đổi sang linh vật khác *(Mèo, Cáo, Gấu, Robot, Nhân vật chibi thương hiệu...)*:

## Bước 1 — Tạo 1 tấm ảnh lưới `2 hàng × 3 cột` (6 dáng) trên nền trắng tinh `#FFFFFF`
Dùng công cụ tạo ảnh (Nano Banana / Midjourney / GPT Image) với 6 dáng theo đúng thứ tự:
1. **Hàng 1, Cột 1 (`curious`):** Tay chống cằm thắc mắc + dấu `?` vẽ tay.
2. **Hàng 1, Cột 2 (`shocked`):** Hai tay ôm má ngạc nhiên + dấu `!!` vẽ tay.
3. **Hàng 1, Cột 3 (`pointing`):** Một tay chỉ lên thuyết trình tự tin.
4. **Hàng 2, Cột 1 (`magnifier`):** Cầm kính lúp soi kỹ.
5. **Hàng 2, Cột 2 (`eureka`):** Chỉ tay lên trên + bóng đèn vàng lóe sáng.
6. **Hàng 2, Cột 3 (`sign`):** Hai tay giơ 1 **tấm bảng trắng trơn viền gỗ** trước ngực *(để trống không viết chữ để Remotion tự điền chữ tiếng Việt chuẩn nét)*.

## Bước 2 — Chạy 1 lệnh tự động tách nền & ghép cặp mỏ đóng/mở
```bash
python scripts/prepare_mascot.py path/to/new_mascot_2x3.jpg --out-dir remotion-app/public/mascot
```
Script tự động:
- Cắt 6 ô và tách sạch nền trắng ngoài viền (giữ nguyên tròng mắt trắng & tấm bảng trắng).
- Ghép cặp `_closed.png` và `_open.png` bằng chính nét vẽ gốc của linh vật.
- Xuất ảnh kiểm tra 1:1 `mascot_beak_pairs_qc.jpg` để bạn soi ngay trước khi render.

## Bước 3 — Chạy lại `build_episode.py`
Toàn bộ video tự động đổi sang linh vật mới và nhép miệng chuẩn `Rhubarb Lip Sync` mà không cần sửa 1 dòng code nào!
