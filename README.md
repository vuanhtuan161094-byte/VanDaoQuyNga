# Vạn Đạo Quy Ngã

Tiểu thuyết nguyên tác tiếng Việt — hắc ám tu tiên, quyền mưu, quỷ dị. N4.11: bộ dữ liệu công khai được tách khỏi hồ sơ tác giả riêng.

- `world-database/`: danh mục có ID, nguồn, trạng thái; xem `PUBLIC_STATUS.json`.
- `bible/`: quy luật nền và vận hành.
- `chapters/drafts/`: toàn văn ba chương N3 chép lại từ chat (DRAFT, chưa đối chiếu byte với bản export chat), chưa khóa canon.
- `ledgers/`: dữ liệu hiện hành đã được lọc.
- `skill/`: Xianxia Novel Master V1.0.
- `tools/`: kiểm tra tham chiếu, trạng thái, hash bản thảo và giới hạn công khai.

Bản đầy đủ của tác giả lưu riêng, không commit vào kho này. Không đưa bí mật, chân tướng, kết thúc, hồi đáp hoặc đề cương tương lai lên kho public. Không tự duyệt các hồ sơ PROPOSED. Không viết CH4 trong N4.11. Các mục tiêu số lượng dài hạn còn mở; không tạo hàng nghìn hồ sơ rỗng để đạt chỉ tiêu.

Kiểm tra: `python tools/canon_validator.py` và `python -m unittest discover -s tools -p 'test*.py'`. Không coi PASS cấu trúc là nghiệm thu toàn bộ logic truyện.
