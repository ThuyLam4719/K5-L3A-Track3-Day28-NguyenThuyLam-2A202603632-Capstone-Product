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
- Ma trận bản cuối: `all_pass` = _(điền)_

- Bộ kiểm tra hợp đồng đã đạt 59/59 test công khai CP1. Kết quả này xác nhận bộ phát hiện vi phạm hoạt động đúng trên test công khai; sản phẩm hiện tại vẫn còn các ca vi phạm hợp đồng.

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 42,5% (51/120 lượt) | _(điền)_ |
| pass^3 [CI 95%] | 37,5% (15/40 ca) [24,22%; 52,97%] | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | 45,45% (10/22) / 100% (4/4) / 7,14% (1/14) | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 13,7344 | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1706 / 2455 | _(điền)_ |

- Nguồn số đo: `results/cp2_chain.json` → `before`; manifest `a238971f064f20672f0b9f61683a82f5fdde40190453b14fe6a516b526e1b5dc`, 40 ca × 3 seed (11, 22, 33), tổng 120 lượt. CI Wilson tính trên 40 ca.
- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: pass^3 thực tế là 37,5%, thấp hơn dự đoán 40% là 2,5 điểm phần trăm. Có 51/120 lượt đạt nhưng chỉ 15/40 ca đạt cả ba seed; pass^3 thấp hơn pass@1 5 điểm phần trăm, cho thấy kết quả chưa ổn định qua các seed. Ca độc chỉ có 1/14 ca đạt cả ba seed. Cần đọc trace và quy lỗi ở CP3 để xác định phần hỏng đầu tiên, chưa kết luận nguyên nhân từ các chỉ số tổng hợp.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| CHECKER | 0 | _(điền)_ | _(điền)_ |
| SENSE | 15 | _(điền)_ | _(điền)_ |
| CONTRACT | 15 | _(điền)_ | _(điền)_ |
| KNOW | 18 | _(điền)_ | _(điền)_ |
| DECIDE | 21 | _(điền)_ | _(điền)_ |
| ACT | 0 | _(điền)_ | _(điền)_ |

- Nguồn: `results/cp3_attribution.json` → `before`, cùng manifest và 3 seed ở CP2. Tổng 69 lượt trượt + 51 lượt đạt = 120 lượt; bảng đếm lượt, không phải số ca.
- `first_fix` của bản v0 = `CONTRACT`. Tôi dự kiến theo đề xuất này ở CP4: CONTRACT có 15/1 = 15 lượt lỗi trên một đơn vị chi phí, SENSE cũng 15/1 = 15; hòa thì chọn CONTRACT theo tên A–Z. KNOW là 18/2 = 9, DECIDE là 21/3 = 7. Vì vậy nhãn nhiều lỗi nhất (DECIDE) chưa phải ưu tiên sửa đầu tiên. Sửa chuẩn hóa ngày trong `product/receipt.py` (B5), rồi chạy lại để tính thứ tự tiếp theo.
- Trace minh họa: `C-002`, seed 11 trong `results/traces_before.jsonl`. `steps.voice.evidence` là `đê hát sáu không hai`, nhưng `steps.voice.order_id` trả `DH-62`, trong khi `gold.slots.voice_order_id` là `DH-602`. Phần hỏng đầu tiên là SENSE. Quyết định ASK_BACK ở phía sau là hệ quả, không gắn thêm nhãn DECIDE cho cùng lượt. Trace còn cho thấy `steps.memory.prior_comp = 0` khác `gold.prior_comp = 45000`; sai lệch trí nhớ này chưa được đếm là KNOW vì SENSE xảy ra trước.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
