# Ma trận kiểm thử tích hợp – Chủ đề 04

**Dự án:** Tích hợp ứng dụng thông qua REST API và Portal
**File kiểm thử:** `test_demo.py`
**Nhánh:** `feature/khanh`
**Kết quả chạy gần nhất:** 16/16 lượt kiểm tra đạt
**Log đối chiếu (bản đọc được):** `evidence/test_run_16_checks_readable.txt`
**Ngày xác nhận chạy lại 16/16:** 07/12/2026

**Lưu ý:** Ma trận ghi nhận kết quả thực tế của 16 lượt kiểm tra. TC11 sử dụng mô phỏng ngoại lệ `requests.Timeout` tại lời gọi HTTP tới Finance để kiểm tra cơ chế xử lý lỗi của Portal; không phải phép đo thời gian timeout thực tế.

## 1. Ma trận kiểm thử

| Mã TC | Mục tiêu kiểm thử | Đầu vào / thao tác | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
|---|---|---|---|---|---|
| TC01 | Tra cứu sinh viên có dữ liệu học phí | GET `/api/portal/SV002` | HTTP 200, `status=ok` | HTTP 200, `status=ok` | PASS |
| TC02 | Tra cứu mã sinh viên không tồn tại | GET `/api/portal/SV999` | HTTP 404 | HTTP 404 | PASS |
| TC03 | Kiểm tra mã sinh viên sai định dạng | GET `/api/portal/abc` | HTTP 400 | HTTP 400 | PASS |
| TC04 | Sinh viên tồn tại nhưng chưa có khoản học phí | GET `/api/portal/SV008` | HTTP 200, `status=partial` | HTTP 200, `status=partial` | PASS |
| TC05 | Tạo khoản học phí hợp lệ | POST `/api/fees/SV006`, JSON `{"term":"HK1-2026","amount":9000000}` | HTTP 201 | HTTP 201 | PASS |
| TC06 | Từ chối dữ liệu tạo học phí không hợp lệ | POST `/api/fees/SV006`, JSON `{"amount":-1}` | HTTP 400 | HTTP 400 | PASS |
| TC07 | Finance dừng, Academic còn hoạt động | Dừng Finance; GET `/api/portal/SV001` | HTTP 200, `partial`, vẫn có `student` | HTTP 200, `partial`, còn thông tin sinh viên | PASS |
| TC08 | Cả Academic và Finance đều dừng | Dừng cả hai; GET `/api/portal/SV001` | HTTP 503 | HTTP 503 | PASS |
| TC09 | Academic dừng, Finance hoạt động | Khởi động Finance, giữ Academic dừng; GET `/api/portal/SV001` | HTTP 200, `partial`, `student=null`, Finance có dữ liệu | HTTP 200, `partial`, còn dữ liệu Finance | PASS |
| TC10 | Xác nhận học phí sau khi tạo | POST `/api/fees/SV010`, sau đó GET `/api/fees/SV010` | POST 201; GET 200 và tìm thấy khoản phí vừa tạo | POST 201; GET 200; tìm thấy đúng kỳ và số tiền | PASS |
| TC11 | Kiểm tra Portal khi Finance phát sinh Timeout | Mô phỏng `requests.Timeout` tại lời gọi tới Finance; gọi GET `/api/portal/SV002` bằng Flask test client | Portal xử lý ngoại lệ, trả HTTP 200, `partial`; vẫn có `student`, `finance=null` và cảnh báo Finance | HTTP 200, `partial`, còn thông tin sinh viên, Finance null, có cảnh báo | PASS |
| TC12a | Mã đúng định dạng nhưng không tồn tại | GET `/api/portal/SV000` | HTTP 404 | HTTP 404 | PASS |
| TC12b | Mã thiếu chữ số | GET `/api/portal/SV1` | HTTP 400 | HTTP 400 | PASS |
| TC12c | Mã sử dụng chữ thường | GET `/api/portal/sv001` | HTTP 400 | HTTP 400 | PASS |
| TC12d | Mã chứa ký tự đặc biệt | GET `/api/portal/SV@01` | HTTP 400 | HTTP 400 | PASS |
| TC12e | Không có mã sinh viên trên URL | GET `/api/portal/` | HTTP 404 | HTTP 404 | PASS |

## 2. Tổng hợp kết quả

| Chỉ tiêu | Kết quả |
|---|---:|
| Tổng số lượt kiểm tra | 16 |
| Số lượt đạt | 16 |
| Số lượt không đạt | 0 |
| Tỷ lệ đạt | 100% |

**Kết luận:** Toàn bộ 16 lượt kiểm tra trong lần chạy gần nhất đều đạt kết quả mong đợi. Bộ kiểm thử bao gồm các trường hợp tra cứu dữ liệu, tạo học phí, xử lý lỗi dịch vụ phụ thuộc, mô phỏng Timeout và kiểm tra biên mã sinh viên.

## 3. Môi trường và phạm vi kiểm thử

- Ngôn ngữ: Python.
- Framework API: Flask.
- Thư viện gọi HTTP: Requests.
- Dịch vụ Academic API: `http://127.0.0.1:5001`.
- Dịch vụ Finance API: `http://127.0.0.1:5002`.
- Dịch vụ Portal: `http://127.0.0.1:5000`.
- File kiểm thử tích hợp: `test_demo.py`.

Phạm vi kiểm thử tập trung vào luồng tích hợp giữa Portal và hai dịch vụ Academic, Finance; các phản hồi HTTP; xử lý dữ liệu thiếu; và xử lý khi dịch vụ phụ thuộc không sẵn sàng.

**Giới hạn của TC11:** Kiểm thử thay thế lời gọi `requests.get` tới Finance bằng ngoại lệ `requests.Timeout`. Vì vậy, TC11 xác nhận nhánh xử lý ngoại lệ của Portal, không xác nhận thời gian chờ thực tế của một kết nối mạng.

**Giới hạn dữ liệu:** TC05 và TC10 tạo dữ liệu trong bộ nhớ của Finance API. Các kết quả này không chứng minh dữ liệu được lưu bền vững sau khi khởi động lại dịch vụ.

## 4. Danh sách minh chứng

Các file dưới đây đã được kiểm tra là tồn tại trong thư mục `evidence/`:

| STT | Tên file | Nội dung minh chứng |
|---|---|---|
| 1 | `01_test_all_10_pass.png` | Ảnh kết quả lần chạy cũ 10/10 |
| 2 | `02_tc07_finance_down.png` | TC07 – Finance dừng |
| 3 | `03_tc08_both_services_down.png` | TC08 – cả hai dịch vụ dừng |
| 4 | `04_tc09_academic_down.png` | TC09 – Academic dừng |
| 5 | `05_tc10_post_get.png` | TC10 – POST rồi GET |
| 6 | `06_test_all_16_pass.png` | Kết quả tổng thể 16/16 |
| 7 | `07_tc11_timeout_simulation.png` | TC11 – mô phỏng Finance Timeout |
| 8 | `08_git_status.png` | Trạng thái Git tại thời điểm chụp |
| 9 | `test_run_10_cases.txt` | Log lần chạy cũ |
| 10 | `test_run_12_cases.txt` | Log cũ, giữ lại để đối chiếu |
| 11 | `test_run_16_checks_readable.txt` | Bản đọc được khôi phục từ log 16 lượt |
| 12 | `tc11_timeout_evidence.txt` | Tóm tắt minh chứng TC11, ghi rõ mô phỏng |
| 13 | `test_run_16_checks_20261207_readable.txt` | Log UTF-8 doc duoc, ket qua moi nhat 16/16 |

**Luu y:** `test_run_16_checks_20261207_readable.txt` la log UTF-8 doc duoc cua lan chay moi nhat ngay 07/12/2026. `test_run_16_checks_20261207.txt` la ban ghi tho tu PowerShell, co the loi hien thi tieng Viet. Cac log cu duoc giu lai de doi chieu.

**Lưu ý về ảnh Git:** `08_git_status.png` chỉ phản ánh trạng thái Git tại thời điểm chụp, không phải trạng thái cuối cùng sau các chỉnh sửa tài liệu.

TC11 là mô phỏng ngoại lệ `requests.Timeout`, không phải phép đo thời gian timeout thực tế.

## 5. Phạm vi công việc thành viên C

- Xây dựng và mở rộng bộ kiểm thử tích hợp trong `test_demo.py`.
- Kiểm tra các tình huống thành công, dữ liệu không hợp lệ và dịch vụ phụ thuộc bị dừng.
- Bổ sung kiểm thử mô phỏng Timeout và các trường hợp biên mã sinh viên.
- Tổng hợp kết quả vào ma trận kiểm thử.
- Lưu log và tổ chức minh chứng kiểm thử trong thư mục `evidence/`.

Các thay đổi đối với `academic_api.py`, `finance_api.py` và `portal.py` thuộc phạm vi phụ trách của các thành viên tương ứng; không tự ý thay đổi trong phần việc kiểm thử của thành viên C.

## 6. Kiểm thử HTTP Finance Timeout (TC13)

| Mục | Nội dung |
|---|---|
| Mã kiểm thử | TC13 |
| Mục tiêu | Kiểm tra Portal khi Finance phản hồi chậm vượt thời gian chờ |
| Finance | Dịch vụ giả lập chậm 3 giây |
| Cấu hình Portal | `TIMEOUT = 2` giây |
| Request | `GET /api/portal/SV002` |
| Kết quả HTTP | `200 OK` |
| Kết quả nghiệp vụ | `status = partial`, có dữ liệu sinh viên, `finance = null`, có cảnh báo Finance |
| Ảnh minh chứng | `evidence/09_tc13_finance_http_timeout.png` |
| Ghi chú | `evidence/tc13_finance_http_timeout.txt` |

**Kết luận:** TC13 xác nhận Portal vẫn trả được dữ liệu sinh viên khi Finance giả lập không phản hồi trong thời gian chờ.

**Lưu ý phạm vi:** TC13 là kiểm thử HTTP riêng với Finance giả lập, không thuộc 16 lượt kiểm thử tự động. TC11 vẫn là kiểm thử mô phỏng ngoại lệ `requests.Timeout`.
