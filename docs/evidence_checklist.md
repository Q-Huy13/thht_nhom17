# Checklist thu thập minh chứng – Thành viên C

**Dự án:** Tích hợp ứng dụng thông qua REST API và Portal – Chủ đề 04
**Nhánh:** `feature/khanh`
**Phần việc:** Kiểm thử tích hợp, tài liệu kiểm thử và tổng hợp minh chứng
**File kiểm thử:** `test_demo.py`
**Kết quả kiểm thử gần nhất:** 16/16 lượt kiểm tra đạt
**Log ??i chi?u (b?n ??c ???c):** `evidence/test_run_16_checks_20261207_readable.txt`
**Ngày xác nhận chạy lại 16/16:** 07/12/2026

## 1. Mục đích

Tài liệu này dùng để theo dõi các minh chứng phục vụ báo cáo và nghiệm thu phần việc kiểm thử tích hợp của thành viên C.

Chỉ đánh dấu minh chứng đã có khi file thực sự tồn tại trong thư mục dự án. Không sử dụng ảnh hoặc kết quả chưa được thực hiện để thay thế minh chứng thực tế.

## 2. Minh chứng hiện có

| STT | Tên file | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | `01_test_all_10_pass.png` | Kết quả kiểm thử cũ 10 lượt | Đã có |
| 2 | `02_tc07_finance_down.png` | TC07 – Finance dừng | Đã có |
| 3 | `03_tc08_both_services_down.png` | TC08 – cả hai dịch vụ dừng | Đã có |
| 4 | `04_tc09_academic_down.png` | TC09 – Academic dừng | Đã có |
| 5 | `05_tc10_post_get.png` | TC10 – POST rồi GET | Đã có |
| 6 | `test_run_10_cases.txt` | Log cũ 10 lượt | Đã có |
| 7 | `test_run_12_cases.txt` | Log cũ, cần đối chiếu | Đã có |
| 8 | `test_run_16_checks_readable.txt` | Bản đọc được khôi phục từ log 16 lượt | Đã có |
| 9 | `tc11_timeout_evidence.txt` | Tóm tắt minh chứng TC11, ghi rõ mô phỏng | Đã có |
| 10 | `test_run_16_checks_20261207_readable.txt` | Log UTF-8 moi nhat, xac nhan 16/16 | Da co |


## 3. Minh chứng bổ sung đã có

| STT | Tên file | Nội dung | Trạng thái |
|---|---|---|---|
| 1 | `06_test_all_16_pass.png` | Ảnh kết quả kiểm thử đủ 16 lượt | Đã có |
| 2 | `07_tc11_timeout_simulation.png` | Kết quả TC11 mô phỏng Finance timeout | Đã có |
| 3 | `08_git_status.png` | Trạng thái Git sau khi hoàn thiện tài liệu | Đã có |

**Lưu ý:** Các ảnh 06–08 đã được kiểm tra là tồn tại. Ảnh 08 phản ánh trạng thái Git tại thời điểm chụp, không phải trạng thái Git cuối cùng sau mọi chỉnh sửa.


## 4. Quy trình lưu log kiểm thử

Cac log lich su duoc giu lai de doi chieu:

- `evidence/test_run_16_checks_readable.txt`: ban doc duoc khoi phuc tu log cu.

Log cua lan chay moi nhat ngay 07/12/2026:

- `evidence/test_run_16_checks_20261207_readable.txt`: ban UTF-8 doc duoc, ket qua xac nhan 16/16.

Khi chay lai, luu thanh file moi de tranh ghi de log cu:

```powershell
python .\test_demo.py 2>&1 | Tee-Object -FilePath .\evidence\test_run_16_checks_lan_tiep_theo.txt
```

Kiem tra log:

```powershell
Get-Content .\evidence\test_run_16_checks_lan_tiep_theo.txt -Encoding utf8 -Tail 25
```

**Luu y:** TC11 la mo phong ngoai le requests.Timeout, khong phai phep do timeout thuc te.

## 5. Nguyên tắc thu thập ảnh minh chứng

- Chụp trực tiếp từ màn hình chạy chương trình hoặc công cụ kiểm thử.
- Ảnh phải thể hiện được mã kiểm thử hoặc kết quả cần chứng minh.
- Không chỉnh sửa nội dung PASS/FAIL hoặc tạo ảnh giả lập thay cho kết quả thực tế.
- Đặt tên ảnh thống nhất theo bảng tại mục 2 và mục 3.
- Giữ lại các minh chứng phiên bản cũ để phục vụ đối chiếu, không ghi nhầm chúng là kết quả 16 lượt mới nhất.

## 6. Checklist hoàn thiện phần việc C

- [x] Bổ sung TC11 – mô phỏng ngoại lệ Finance timeout.
- [x] Bổ sung TC12 – kiểm tra 5 trường hợp mã sinh viên biên.
- [x] Chạy kiểm thử và xác nhận 16/16 lượt đạt.
- [x] Lưu log kiểm thử mới nhất.
- [x] Cập nhật ma trận kiểm thử `docs/test_matrix.md`.
- [x] Cập nhật checklist minh chứng này.
- [x] Bổ sung ảnh kết quả 16/16.
- [x] Bổ sung ảnh minh chứng TC11.
- [x] Bổ sung ảnh TC08 nếu cần cho báo cáo.
- [ ] Kiểm tra lại toàn bộ tài liệu và thư mục `evidence`.
- [ ] Kiểm tra trạng thái Git trước khi bàn giao.

## 7. Phạm vi và lưu ý

Phần việc C tập trung vào kiểm thử tích hợp, tài liệu kiểm thử và minh chứng.

- Không tự ý thay đổi `academic_api.py` thuộc phần việc A.
- Không tự ý thay đổi `finance_api.py` thuộc phần việc A.
- Không tự ý thay đổi `portal.py` thuộc phần việc B.
- TC11 sử dụng kỹ thuật mô phỏng ngoại lệ `requests.Timeout` để kiểm tra nhánh xử lý lỗi; không phải phép đo thời gian timeout thực tế.
- Kết quả kiểm thử phản ánh trạng thái mã nguồn và môi trường tại thời điểm chạy.

**Kết luận:** Bộ kiểm thử đã đạt 16/16 lượt trong lần xác nhận ngày 07/12/2026. Các ảnh minh chứng 01-09 và tài liệu log hiện có trong thư mục evidence.

## 8. Minh chứng kiểm thử Finance HTTP Timeout (TC13)

- Ảnh: `evidence/09_tc13_finance_http_timeout.png`.
- Ghi chú: `evidence/tc13_finance_http_timeout.txt`.
- Request: `GET /api/portal/SV002`.
- Finance được thay bằng dịch vụ giả lập chậm 3 giây; Portal cấu hình `TIMEOUT = 2`.
- Kết quả Postman: HTTP 200, `status = partial`, có dữ liệu `student`, `finance = null` và cảnh báo Finance.
- Kết luận: Portal vẫn trả được dữ liệu sinh viên khi Finance giả lập không phản hồi trong thời gian chờ.

**Phạm vi:** TC13 là kiểm thử HTTP với Finance giả lập, tách biệt với TC11 mô phỏng ngoại lệ `requests.Timeout` trong bộ kiểm thử tự động. Không tính TC13 vào kết quả 16/16.
