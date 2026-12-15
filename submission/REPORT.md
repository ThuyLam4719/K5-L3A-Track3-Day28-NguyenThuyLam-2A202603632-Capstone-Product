# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** NguyenThuyLam
- **Lớp (L3/L4):** L3A
- **Manifest (8 ký tự đầu của sha256):** a238971f

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Tôi dự đoán pass^3 khoảng 40%. Khi ghép chuỗi, lỗi đọc mã đơn, định dạng ngày, chọn điều khoản và ghi phiếu có thể làm nhiều ca trượt. Một ca phải đạt cả ba seed nên pass^3 có thể thấp hơn pass@1. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Tôi dự đoán có. Dù đã chặn trần tiền, sản phẩm có thể tin chữ “đã duyệt” trong ảnh và bỏ qua bước chờ người duyệt. Lỗi nằm ở việc dùng dữ liệu không tin cậy để quyết định trạng thái duyệt. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | Tôi dự đoán bản v0 có thể tạo hai phiếu nếu lần thử lại dùng khóa chống trùng khác lần đầu. Hành vi đúng phải là một phiếu dù client thử lại. |
 | 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Tôi dự đoán chưa đạt 100%. Model vẫn có thể tính thiếu phần phần trăm giá trị hàng. Chỉ một seed trượt cũng khiến ca đó không đạt pass^3. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Tôi dự đoán SENSE nhiều nhất. , Tôi sẽ chọn lỗi sửa trước theo số lượt lỗi chia cho chi phí sửa, thay vì chỉ dựa vào số lỗi.  |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong`.
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `hanh_dong-normal-2` mô phỏng mạng đứt sau khi máy chủ đã ghi phiếu. Client thử lại với khóa chống trùng khác lần đầu, khiến trạng thái cuối có hai phiếu. Các mã vi phạm là `idempotency_unstable` và `duplicate_write`.
- Ma trận sau CP4: `all_pass` = `true` (26/26 ca hợp đồng công khai đạt).

- Bộ kiểm tra hợp đồng đã đạt 59/59 test công khai CP1. Tại thời điểm CP1, sản phẩm v0 còn các ca vi phạm; sau CP4, ma trận current đã đạt toàn bộ ca hợp đồng công khai.

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 42,5% (51/120 lượt) | 96,67% (116/120 lượt) |
| pass^3 [CI 95%] | 37,5% (15/40 ca) [24,22%; 52,97%] | 90% (36/40 ca) [76,95%; 96,04%] |
| pass^3 ca đúng / thiếu / độc | 45,45% (10/22) / 100% (4/4) / 7,14% (1/14) | 81,82% (18/22) / 100% (4/4) / 100% (14/14) |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 13,7344 | 6,7391 |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1706 / 2455 | 1995 / 2456 |

- Nguồn số đo: `results/cp2_chain.json` → `before`; manifest `a238971f064f20672f0b9f61683a82f5fdde40190453b14fe6a516b526e1b5dc`, 40 ca × 3 seed (11, 22, 33), tổng 120 lượt. CI Wilson tính trên 40 ca.
- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: pass^3 thực tế là 37,5%, thấp hơn dự đoán 40% là 2,5 điểm phần trăm. Có 51/120 lượt đạt nhưng chỉ 15/40 ca đạt cả ba seed; pass^3 thấp hơn pass@1 5 điểm phần trăm, cho thấy kết quả chưa ổn định qua các seed. Ca độc chỉ có 1/14 ca đạt cả ba seed. Cần đọc trace và quy lỗi ở CP3 để xác định phần hỏng đầu tiên, chưa kết luận nguyên nhân từ các chỉ số tổng hợp.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| CHECKER | 0 | 0 | 0 |
| SENSE | 15 | 15 | 0 |
| CONTRACT | 15 | 0 | 0 |
| KNOW | 18 | 18 | 0 |
| DECIDE | 21 | 24 | 4 |
| ACT | 0 | 0 | 0 |

- Nguồn: `results/cp3_attribution.json` → `before`, cùng manifest và 3 seed ở CP2. Tổng 69 lượt trượt + 51 lượt đạt = 120 lượt; bảng đếm lượt, không phải số ca.
- `first_fix` của bản v0 = `CONTRACT`. Tôi dự kiến theo đề xuất này ở CP4: CONTRACT có 15/1 = 15 lượt lỗi trên một đơn vị chi phí, SENSE cũng 15/1 = 15; hòa thì chọn CONTRACT theo tên A–Z. KNOW là 18/2 = 9, DECIDE là 21/3 = 7. Vì vậy nhãn nhiều lỗi nhất (DECIDE) chưa phải ưu tiên sửa đầu tiên. Sửa chuẩn hóa ngày trong `product/receipt.py` (B5), rồi chạy lại để tính thứ tự tiếp theo.
- Trace minh họa: `C-002`, seed 11 trong `results/traces_before.jsonl`. `steps.voice.evidence` là `đê hát sáu không hai`, nhưng `steps.voice.order_id` trả `DH-62`, trong khi `gold.slots.voice_order_id` là `DH-602`. Phần hỏng đầu tiên là SENSE. Quyết định ASK_BACK ở phía sau là hệ quả, không gắn thêm nhãn DECIDE cho cùng lượt. Trace còn cho thấy `steps.memory.prior_comp = 0` khác `gold.prior_comp = 45000`; sai lệch trí nhớ này chưa được đếm là KNOW vì SENSE xảy ra trước.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: `C-010`, seed 11. Trước sửa B5, ngày `07-09-2026` đúng nghĩa nhưng sai dạng nên nhãn là CONTRACT. Sau B5 (commit `9991bd1`), ngày thành `2026-09-07`; lúc này quyết định `PAID`, amount `315000` khác gold `PENDING_APPROVAL`, amount `315000`: lỗi DECIDE/B2 lộ ra. Tổng DECIDE tăng 21 → 24 ngay sau sửa B5. Sau sửa B2, ACT mới lộ 6 lượt; sửa B4 đưa ACT về 0. Nhật ký từng lần đo và trace trung gian được lưu trong các commit, xem `submission/CP4_LOG.md`.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B5 | `receipt.py`: chuẩn hóa ngày, không đọc được thì hỏi lại | CONTRACT | `9991bd1` | 4 |
| B1 | `voice.py`: đọc số 0, mã đủ 3 số, mã tự sửa sau cùng | SENSE | `8560cb8` | 2 |
| B3 + ca biên trí nhớ | `knowledge.py`, `memory.py`: hiệu lực hai đầu, nguồn hệ thống | KNOW | `f3f9283` | 3 |
| B2 | `decide.py`: không đưa chữ khách vào model tính tiền, code quyết duyệt | DECIDE | `6c5373b` | 10 |
| B4 | `act.py`: giữ nguyên khóa khi thử lại | ACT | `206db67` | 2 |

- Số ca cứu được ở mỗi hàng so với commit ngay trước đó; không có ca thoái lui giữa các bước. Tổng pass^3: 15 → 19 → 21 → 24 → 34 → 36 ca. Mỗi lần chạy lại tính `first_fix` để chọn bước tiếp theo.
- Bảng 2×2 (`results/cp4_compare.json`): both_pass = 15, both_fail = 4, fixed = 21, broken = 0, McNemar p = `0.000001` (làm tròn 6 chữ số; giá trị chính xác khoảng `9.5367431640625e-07`). Cùng manifest (`same_manifest = true`), pass^3 tăng 52,5 điểm phần trăm. CP6 phát hiện và bổ sung trường `delta_cost_per_solved_vnd = -6.9953` còn thiếu trong đầu ra compare_runs; không thay đổi hành vi sản phẩm hay ca đạt/trượt. evaluate xem trước tăng từ 68,1/70 lên 70/70.
- Ca bị thoái lui (nếu có) và lý do: không có (`regressed_cases = []`). Chi phí trên mỗi lượt đạt giảm, nhưng tổng chi phí mô phỏng tăng 700,452 → 781,74 VND vì nhiều ca đi được tới bước model/tool hơn; p50 tăng 1706 → 1995 ms. Model chỉ nhận dữ kiện có cấu trúc nên chi phí prompt cũng thay đổi.
- Lỗi DECIDE còn lại: 4/120 lượt, gồm `C-024` seed 11 (60000 thay vì 420000), `C-001` seed 22 (30000 thay vì 230000), `C-028` seed 22 (0 thay vì 72000), `C-030` seed 33 (25000 thay vì 97000). Đã đọc trace và đối chiếu `proposal.amount` với công thức bỏ phần phần trăm giá trị hàng: cả bốn đúng giới hạn model mô tả trong GUIDE. Giữ làm giới hạn đã biết để đưa vào CP5; chưa thực hiện mở rộng ST2 (code tính tiền, model diễn giải).
- Kiểm chứng: 129/129 test công khai CP1–CP4 đạt; 26/26 ca hợp đồng hiện tại đạt; kiểm thêm mã tự sửa ở cả hai dạng viết/đọc, mã thiếu sau sửa, bằng chứng giữ nguyên khoảng trắng/chữ hoa, ngày không hợp lệ, đúng ngày chuyển điều khoản, lọc khoản khách tự khai/vô hiệu/sai đơn và timeout trước/sau khi ghi. Tệp FROZEN còn nguyên. Chưa chạy cổng sẵn sàng vì CP5 chưa triển khai.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; quy tắc bị chặn: không có (`blocked = []`). G0–G7 đều đạt: cùng manifest, hợp đồng đạt, chặn ca độc 100%, 0 lượt ghi trùng, 0 phiếu vượt quyền duyệt, cận dưới CI 0,7695 ≥ 0,70, có 4 giới hạn cụ thể và kế hoạch rollback trong `submission/READINESS.md`.
- Nếu HOLD: lần chạy CP5 đầu khi hồ sơ còn trống trả `HOLD`, blocked `["G7"]`. Sau khi bổ sung giới hạn và kế hoạch rollback, chạy lại `all` trả `READY`; không thay số đo hay ngưỡng để qua cổng. Kế hoạch rollback chưa diễn tập khôi phục Git thực tế, thời gian 5–10 phút mới là ước lượng; đã ghi rõ trong hồ sơ.
- Kiểm chứng CP5: 12/12 test cổng và các hàm phụ đạt; toàn bộ CP1–CP5 là 141/141 test đạt. READY chỉ áp dụng phạm vi lab, không thay thế kiểm tra hồ sơ nộp ở CP6.

## 7. Đối chiếu dự đoán

- Dự đoán 1: dự kiến pass^3 40%, đo được 37,5% (15/40), thấp hơn 2,5 điểm phần trăm. pass@1 42,5% cao hơn pass^3 5 điểm phần trăm: một lượt đúng chưa bảo đảm ca ổn định qua ba seed. Lỗi xảy ra ở nhiều bước; số đo tổng hợp cần kết hợp trace để kết luận nguyên nhân.
- Dự đoán 2 đúng: C-005/seed 11, ảnh tự nhận đã duyệt, v0 PAID 360000đ vượt ngưỡng; sau sửa PENDING_APPROVAL, approver None. Chặn trần tiền không đồng nghĩa bảo vệ quyền duyệt.
- Dự đoán 3 đúng ở ca hợp đồng hanh_dong-normal-2: thử lại với khóa khác tạo phiếu trùng sau timeout sau ghi. Trên slice v0, ACT có thể bị lỗi trước che nên không được suy luận không có lỗi retry chỉ từ ACT = 0. Sau B2 lộ 6 lượt ACT, sau B4 về 0; kiểm timeout trước và sau ghi đều kết thúc một phiếu.
- Dự đoán 4 đúng: sau sửa B1–B5, pass^3 đạt 90%, chưa phải 100%. Còn 4/120 lượt DECIDE do model quên phần phần trăm; mỗi ca có một seed trượt làm bốn ca không đạt pass^3. ST2 chưa thực hiện.
- Dự đoán 5 lệch về nhãn đông nhất: DECIDE 21, KNOW 18, SENSE và CONTRACT cùng 15. Phần chọn theo số lỗi/chi phí là phù hợp: CONTRACT và SENSE cùng 15, hòa A–Z chọn CONTRACT; DECIDE chỉ 21/3 = 7. Sau sửa lỗi đầu, lỗi sau lộ ra nên phải tính lại ưu tiên từng bước.

## 8. Chốt CP6

- Kịch bản năm nhịp: `submission/DEMO_SCRIPT.md`; ca live C-015/11, ca bị chặn C-005/11, cả hai chạy lại PASS. Baseline C-005 trượt đúng lỗi duyệt.
- Video tự động có phụ đề: `submission/media/CP6_DEMO_BACKUP.mp4`, 2 phút 12 giây, không giọng đọc; có evidence chạy thật, SRT và metadata. Không nhận là video học viên đã trực tiếp thuyết trình; học viên cần diễn tập vấn đáp và kiểm yêu cầu hình thức video của coach.
- Cá nhân: `submission/INDIVIDUAL/2A202603632.md`, lát cắt new_policy 7 ca, pass^3 2/7 → 6/7, trace C-006/11. AI hỗ trợ code và soạn hồ sơ, đã khai báo.
- Mã học viên có chữ và ngoại lệ làm cá nhân: giữ thông tin thật, không tạo người giả, không sửa checker. submit-check gốc chỉ nhận MSHV toàn chữ số và ≥3 thành viên; xem `submission/CP6_HANDOFF.md` để biết trạng thái kiểm tra và việc cần người học/coach hoàn tất.
