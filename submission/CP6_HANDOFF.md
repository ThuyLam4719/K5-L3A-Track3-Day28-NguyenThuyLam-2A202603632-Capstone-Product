# Bàn giao CP6 · Nguyễn Thùy Lam

## Đã chuẩn bị và kiểm chứng

- REPORT hoàn chỉnh, READINESS nhất quán với gate READY, kịch bản demo 5 phút 30 giây và ít nhất 3 câu vấn đáp có số.
- Cá nhân: `INDIVIDUAL/2A202603632.md`, đúng mã đang có trong TEAM.md; lát cắt B3/new_policy, 7 ca, pass^3 2/7 → 6/7, trace C-006 seed 11.
- Script `demo.py` chạy lại C-015 seed 11 và C-005 seed 11 đều PASS. Baseline C-005 FAIL đúng lỗi vượt duyệt.
- Video `media/CP6_DEMO_BACKUP.mp4`: 132 giây, 1280×720, 660 khung hình đã giải mã kiểm chứng; video tự động từ evidence chạy thật, phụ đề tiếng Việt, không giọng đọc. Có SRT và metadata. Không phải quay học viên trực tiếp trình bày.
- 141/141 test đạt, run.py all đạt mọi bước, cổng READY, evaluate công khai 70/70. Không sửa FROZEN hoặc dữ liệu đóng băng. Không commit results/score_public.json.
- CP6 đã hoàn thiện trường delta_cost_per_solved_vnd và làm tròn p 6 chữ số ở compare_runs theo đầu ra fixture công khai; đã chạy lại toàn bộ test/evaluate. Không sửa model hoặc số đo bằng tay.

## Hạn chế bộ kiểm tra gốc

`run.py submit-check` vẫn có thể báo CHƯA SẴN SÀNG NỘP ở mục thành viên: yêu cầu ≥3 người và MSHV chỉ có chữ số, nên không nhận dòng thật `2A202603632` của học viên làm cá nhân. Coach đã cho phép làm cá nhân theo xác nhận của học viên trong hội thoại. Không tạo người giả, không đổi mã hoặc sửa run.py để vượt kiểm tra. Đề nghị coach kiểm hồ sơ cá nhân bằng mã đầy đủ và xử lý ngoại lệ theo xác nhận đã có.

MP4 hiện có bản local. Link trực tuyến sẽ được ghi vào DEMO_SCRIPT khi tệp đã xuất bản thành công; không chèn URL giả. Nếu chưa có link, đây là một mục chưa đạt riêng của submit-check, cần tải tệp lên nơi coach truy cập được.

## Học viên cần trực tiếp hoàn tất

1. Đọc lại báo cáo và phần cá nhân, tự bảo vệ được code/trace trong vấn đáp 3 phút. Kết quả kiểm chứng của AI không thay thế phần vấn đáp cá nhân.
2. Xem video có phụ đề đã tạo. Nếu coach yêu cầu video học viên trực tiếp diễn tập nhịp 2/3, dùng lệnh trong DEMO_SCRIPT quay lại; hiện chưa có lời nói hoặc hình ảnh học viên.
3. Theo cách nộp ngoại lệ làm cá nhân mà coach đã xác nhận; giữ nguyên MSHV thật. Hạn và mục LMS theo thông báo lớp, chưa có trong repo.
4. Sau khi các yêu cầu hồ sơ/ngoại lệ được chấp nhận, chốt tag nop-d28 ở commit cuối, push và nộp URL repo + SHA 40 ký tự lên LMS. Chưa nộp LMS hoặc tuyên bố bộ kiểm tra gốc đã đạt khi thực tế còn chặn.

## Lệnh kiểm tra / demo

```powershell
.\.venv\Scripts\python.exe run.py test
.\.venv\Scripts\python.exe run.py all
.\.venv\Scripts\python.exe evaluate.py
.\.venv\Scripts\python.exe run.py submit-check
.\.venv\Scripts\python.exe submission/demo.py --case C-015
.\.venv\Scripts\python.exe submission/demo.py --case C-005
.\.venv\Scripts\python.exe run.py slice --mshv 2A202603632
```
