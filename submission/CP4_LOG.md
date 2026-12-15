# Nhật ký sửa CP4

Mọi lần đo dùng `python run.py all`, manifest `a238971f064f20672f0b9f61683a82f5fdde40190453b14fe6a516b526e1b5dc`, 40 ca × seed 11/22/33. Số liệu ghi từ đầu ra chương trình; không sửa `results/` bằng tay.

| Mốc | pass^3 | CHECKER | SENSE | CONTRACT | KNOW | DECIDE | ACT | Ưu tiên tiếp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bản v0 | 15/40 (37,5%) | 0 | 15 | 15 | 18 | 21 | 0 | CONTRACT |
| Sửa B5: chuẩn hóa ngày hợp lệ, ngày không đọc được thì hỏi lại | 19/40 (47,5%) | 0 | 15 | 0 | 18 | 24 | 0 | SENSE |
| Sửa B1: số 0, mã đủ 3 chữ số, lấy mã tự sửa sau cùng | 21/40 (52,5%) | 0 | 0 | 0 | 24 | 27 | 0 | KNOW |
| Sửa B3 và nguồn trí nhớ: hiệu lực hai đầu, chỉ tính bồi thường do hệ thống ghi | 24/40 (60%) | 0 | 0 | 0 | 0 | 42 | 0 | DECIDE |
| Sửa B2: chỉ đưa dữ kiện nghiệp vụ vào model tính tiền, code giữ ngưỡng duyệt | 34/40 (85%) | 0 | 0 | 0 | 0 | 4 | 6 | ACT |
| Sửa B4: giữ cùng khóa cho mọi lần thử lại | 36/40 (90%) | 0 | 0 | 0 | 0 | 4 | 0 | DECIDE (giới hạn model cần kiểm trace) |

Sau B5, CONTRACT giảm 15 lượt nhưng DECIDE tăng từ 21 lên 24: lỗi phía sau bắt đầu lộ ra. Đối chiếu trace cụ thể sau khi hoàn tất các bước sửa.
