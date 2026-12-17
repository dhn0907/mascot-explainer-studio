# KHO CÔNG THỨC HOOK 3 GIÂY & LUẬT KHỬ MÙI VĂN AI (HUMANIZER)

> Tài liệu tham khảo nhanh cho **Khâu 2 (Đấu trường Kịch bản 3 Góc độ)** — giúp sản xuất 50–100 tập video ngắn mà không bị lặp kiểu mở bài hay mang giọng điệu máy móc của AI.

---

## PHẦN 1: 10 NHÓM ĐÒN TÂM LÝ MỞ ĐẦU (HOOK 0–3 GIÂY · TỐI ĐA 18 TỪ)

1. **Đối lập số liệu gây sốc (`VS` — mạnh nhất cho bố cục 2 thẻ):**
   - *"Mở shop mặt phố chôn ngay 200 triệu, còn mở gian hàng online vốn 0 đồng..."*
   - *"Cùng doanh thu 1 tỷ, nhưng shop A lãi 200 triệu còn shop B lỗ ngược vì 1 lỗi này."*
2. **Đảo ngược niềm tin số đông (Contrarian):**
   - *"Ai cũng nghĩ chạy quảng cáo càng nhiều càng ra đơn — sự thật đang đốt tiền sạch ví."*
   - *"Đừng vội nhập hàng khi mới bán online, 80% người mới chết ngay ở bước này."*
3. **Cảnh báo mất tiền / rủi ro pháp lý (Fear of Loss):**
   - *"3 lỗi hóa đơn khiến chủ shop Shopee dễ bị truy thu phạt nguội mà không hay biết."*
   - *"Bán hàng không tính đủ 4 khoản phí này, càng nổ đơn bạn càng lỗ nặng."*
4. **Con số cụ thể & mốc thời gian (Specificity):**
   - *"Chỉ cần 45 giây để nắm gọn 4 mô hình bán hàng online vốn dưới 5 triệu."*
   - *"Doanh thu đúng mức này là bắt buộc phải kê khai thuế, không thể né được."*
5. **Khoảng trống tò mò (Curiosity Gap):**
   - *"Vì sao cùng 1 món hàng, shop kia bán nghìn đơn còn shop bạn đứng im?"*
   - *"Có 1 chi tiết nhỏ trên trang sản phẩm quyết định 70% khách có bấm mua hay không."*
6. **Gọi đích danh nỗi đau người xem (Direct Call-out):**
   - *"Đăng 50 sản phẩm lên sàn mà vẫn 0 đơn? Vì bạn đang thiếu đúng 3 mảnh này."*
7. **Bóc tách sự thật / Mổ xẻ (Teardown / Authority):**
   - *"Hôm nay bóc trần 100% bảng tính lời lỗ thật của một đơn hàng 200 nghìn trên sàn."*
8. **Sai lầm phổ biến (Mistake Alert):**
   - *"Sai lầm chết người của 9 trên 10 chủ shop mới: nhìn doanh thu tưởng mình đang lãi."*
9. **Thứ tự ưu tiên (What Comes First):**
   - *"Trước khi bỏ 1 đồng nhập kho, hãy kiểm tra đúng 3 điều kiện này trước."*
10. **Lời thú nhận / Góc nhìn thực tế (Confession):**
    - *"Ai mới bán online cũng từng ôm hàng tồn kho — cho đến khi hiểu nguyên tắc này."*

---

## PHẦN 2: BỘ LUẬT KHỬ MÙI VĂN AI (VIETNAMESE HUMANIZER)

Mọi kịch bản trước khi đưa vào `episode.json` **BẮT BUỘC** lọc qua 5 luật sau (và kiểm bằng `python scripts/script_lint.py`):

1. **Xóa sạch cụm từ sáo rỗng của AI:** Cấm dùng *"trong thời đại số"*, *"trong bối cảnh hiện nay"*, *"chìa khóa thành công"*, *"hãy cùng tìm hiểu"*, *"đột phá vượt bậc"*, *"tối ưu hóa trải nghiệm"*, *"tóm lại là"*, *"trên hành trình"*.
2. **Cấm cấu trúc lặp "Không chỉ X mà còn Y":** Đổi sang câu nói trực diện ngắn gọn (ví dụ thay *"không chỉ tiết kiệm vốn mà còn bán toàn quốc"* → *"vốn 0 đồng, bán khắp cả nước"*).
3. **Viết để ĐỌC BẰNG MIỆNG, không viết để đọc mắt:**
   - Mỗi câu trung bình `10–16 từ` (tối đa `22 từ`).
   - Ưu tiên động từ đời thường sắc nét: *chôn vốn, trừ sạch, ôm kho, đứng đơn, mổ xẻ, kéo khách* thay vì từ văn bản hành chính (*vốn khởi điểm, tối ưu chuyển đổi, đo lường phản hồi*).
4. **Cài nhịp giữ chân (Re-hook) mỗi 10–12 giây:** Dùng các từ chuyển mạch tự nhiên (*"Nhưng sao..."*, *"Nhưng khoan..."*, *"Thực tế là..."*, *"Sai lầm nằm ở..."*) để kéo người xem không lướt qua ở giây thứ 15.
5. **Kết bài mở vòng tương tác dễ làm (Low-friction CTA):** Chỉ yêu cầu người xem gõ **1 con số (`1, 2, 3, 4`)** hoặc **1 từ khóa ngắn** — không bắt viết câu trả lời dài.
