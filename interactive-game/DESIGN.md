# Vạn Đạo Quy Ngã — RPG tu tiên dạng văn bản

## Quyết định đã duyệt (2026-12-01)
- Thể loại chính: RPG tu tiên dạng văn bản, truyện tương tác và thế giới tự vận động.
- Người chơi có lựa chọn tạo ra hậu quả khác nhau, được đánh quái, farm tài nguyên, tìm kho báu và lựa chọn bảo vật.
- Vô Danh Đạo Thai kết tinh và phát triển khác nhau theo hành động, tri thức, nguồn lực và cách sử dụng; không độc quyền cơ duyên, không mặc định trang bị của nam chính tốt nhất.
- Tận dụng quy luật thế giới và dữ liệu Vạn Đạo Quy Ngã đã duyệt. Nhánh chơi không sửa chính sử tiểu thuyết; không viết chương 4. Không đưa chân tướng tác giả chưa tiết lộ vào repo public.

## Đề xuất triển khai (chưa phải quyết định cân bằng cuối)
- Web offline trước, lấy interactive-game/index.html V0.1 làm nền; văn bản là trọng tâm, UI gọn, không phụ thuộc AI/API khi chơi.
- Tách world data (ID ổn định), state, luật giải quyết hành động, sự kiện có điều kiện, trình kể chuyện và save có phiên bản. Dữ liệu game riêng với canon truyện; không ghi đè nguồn.
- Lựa chọn có tiền điều kiện, chi phí, thời gian và hệ quả; NPC có tri thức hữu hạn, mục tiêu, tài nguyên và phương án thay thế. Thế giới tiến theo thời gian hành động, không phải mỗi lần mở menu.
- Combat theo lượt: thông tin quan sát được, kỹ năng, phòng thủ, rút lui, tiêu hao, thương thế; chiến lợi phẩm theo sinh thái, không farm vô hạn không hệ quả.
- Đạo Thai: kinh nghiệm và mẫu vật có nguồn gốc, độ tương thích, tiêu hao, giới hạn; hình thái kết tinh dựa trên tổ hợp đặc tính chứ không chỉ chọn một lớp nghề cố định. Có thể bỏ lỡ hoặc từ chối Đạo Thai.
- Kết cục cục bộ và kết cục cuộc đời; không bắt buộc mọi nhánh hội tụ. Ký sự và save cho phép tiếp tục hoặc chơi lại; không giả định mọi lựa chọn đều có lợi.

## Lô tiếp theo đề xuất: G1 — Thanh Hà Trấn playable
1. Mở rộng cảnh truyện, địa điểm, lựa chọn, NPC độc lập và nhiệm vụ có hậu quả.
2. Hoàn thiện combat, sinh thái quái, kho đồ, trang bị, chợ, luyện dược và bí cảnh có tranh đoạt.
3. Đạo Thai tích lũy đặc tính, kết tinh nhiều hướng, đánh đổi và cơ duyên của NPC.
4. Save/load, lịch sử lựa chọn, điều kiện kết cục, kiểm thử đường chơi khác biệt; giữ một bản Web chơi được.
5. Sau G1 mới mở rộng Đông Châu và các cảnh giới khác, tránh tạo hàng nghìn sự kiện rỗng.

## Trạng thái
V0.1 hiện có prototype HTML. Chưa nghiệm thu giao diện thực tế, chưa tích hợp toàn bộ dữ liệu N4.11, chưa hoàn thành N4.12. Tệp này xác lập hướng đi, không tuyên bố các hệ thống đề xuất đã được triển khai.
