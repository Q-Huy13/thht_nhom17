# Ma trận kiểm thử tích hợp -- Chủ đề 04

**Dự án:** Tích hợp ứng dụng thông qua REST API và Portal  
**File kiểm thử:** `test_demo.py`  
**Nhánh:** `feature/khanh`  
**Commit:** `6803a1c` -- `test: improve integration test coverage`  
**Kết quả chạy gần nhất:** 10/10 test đạt  
**Lưu ý:** Ma trận này ghi nhận đúng kết quả đã chạy trong terminal ngày 05/12/2026. Các test timeout và kiểm thử biên chưa được xác nhận, vì vậy không đánh dấu PASS.

## 1. Ma trận kiểm thử

| Mã TC | Mục tiêu kiểm thử | Đầu vào / thao tác | Kết quả mong đợi | Kết quả thực tế đã ghi nhận | Đánh giá |
|---|---|---|---|---|---|
| TC01 | Tra cứu sinh viên có dữ liệu học phí | GET `/api/portal/SV002` | HTTP 200, `status = ok` | HTTP 200, trạng thái `ok` | PASS |
| TC02 | Tra cứu mã sinh viên không tồn tại | GET `/api/portal/SV999` | HTTP 404 | HTTP 404 | PASS |
| TC03 | Kiểm tra mã sinh viên sai định dạng | GET `/api/portal/abc` | HTTP 400 | HTTP 400 | PASS |
| TC04 | Sinh viên tồn tại nhưng chưa có khoản học phí | GET `/api/portal/SV008` | HTTP 200, `status = partial` | HTTP 200, trạng thái `partial` | PASS |
| TC05 | Tạo khoản học phí hợp lệ | POST `/api/fees/SV006`, JSON `{"term":"HK1-2026","amount":9000000}` | HTTP 201 | HTTP 201 | PASS |
| TC06 | Từ chối dữ liệu tạo học phí không hợp lệ | POST `/api/fees/SV006`, JSON `{"amount":-1}` | HTTP 400 | HTTP 400 | PASS |
| TC07 | Kiểm tra Portal khi Finance dừng, Academic còn hoạt động | Dừng Finance; GET `/api/portal/SV001` | HTTP 200, `status = partial`, vẫn có `student` | HTTP 200, trạng thái `partial`, có thông tin sinh viên | PASS |
| TC08 | Kiểm tra Portal khi cả Academic và Finance đều dừng | Dừng cả hai; GET `/api/portal/SV001` | HTTP 503 | HTTP 503 | PASS |
| TC09 | Kiểm tra Portal khi Academic dừng, Finance hoạt động | Khởi động lại Finance, giữ Academic dừng; GET `/api/portal/SV001` | HTTP 200, `status = partial`, `student = null`, `finance` có dữ liệu | HTTP 200, trạng thái `partial`, có dữ liệu Finance | PASS |
| TC10 | Kiểm tra dữ liệu học phí sau khi tạo | POST `/api/fees/SV010` với `{"term":"HK2-2026","amount":7500000}`, sau đó GET `/api/fees/SV010` | POST HTTP 201; GET HTTP 200 và tìm thấy khoản phí vừa tạo | POST HTTP 201; GET HTTP 200; tìm thấy đúng kỳ và số tiền | PASS |

## 2. Tổng hợp kết quả

- Tổng số test đã chạy: **10**
- Số test đạt: **10**
- Số test không đạt: **0**
- Tỷ lệ đạt: **100%**

## 3. Môi trường và cách chạy

Chạy tại thư mục gốc của dự án bằng lệnh:

```powershell
python .\test_demo.py
```

Các dịch vụ được script khởi động tự động:

- Academic API: `http://127.0.0.1:5001`
- Finance API: `http://127.0.0.1:5002`
- Portal: `http://127.0.0.1:5000`

Thư viện sử dụng: Flask và Requests.

## 4. Các kiểm thử còn cần bổ sung

| Mã dự kiến | Nội dung | Điều kiện trước khi thực hiện | Trạng thái |
|---|---|---|---|
| TC11 | Finance phản hồi chậm hơn thời gian timeout của Portal | Thành viên phụ trách Finance bổ sung cơ chế `?delay=` hoặc cách mô phỏng độ trễ đã thống nhất | CHƯA THỰC HIỆN |
| TC12+ | Kiểm thử biên mã sinh viên như `SV000`, `SV1`, `sv001` và ký tự đặc biệt | Thống nhất quy tắc đầu vào và kết quả mong đợi với nhóm | CHƯA THỰC HIỆN |

**Quan trọng:** TC11 và TC12+ là các kiểm thử mở rộng đang đề xuất, không nằm trong kết quả 10/10 đã chạy. Không ghi chúng là đã hoàn thành.

## 5. Minh chứng đã có và cần bổ sung

Các minh chứng hiện có trong thư mục `evidence/`:

1. `01_test_all_10_pass.png` -- ảnh kết quả chạy 10/10 test đạt.
2. `02_tc07_finance_down.png` -- ảnh minh chứng TC07: Finance dừng, Academic còn hoạt động.
3. `03_tc08_both_services_down.png` -- ảnh minh chứng TC08: cả hai dịch vụ dừng.
4. `04_tc09_academic_down.png` -- ảnh minh chứng TC09: Academic dừng, Finance hoạt động.
5. `05_tc10_post_get.png` -- ảnh minh chứng TC10: POST tạo khoản phí và GET đọc lại dữ liệu.
6. `test_run_10_cases.txt` -- file ghi lại kết quả chạy kiểm thử.

Các minh chứng chưa thấy trong danh sách file đã kiểm tra:

- Ảnh `git status` sau khi hoàn tất tài liệu.
- Ảnh Postman hoặc log tương ứng với các API và tình huống lỗi do thành viên A/B cung cấp.
- Ảnh hoặc bản ghi riêng cho TC11 sau khi cơ chế mô phỏng độ trễ được triển khai và test thực tế.

Log Portal có thể được dùng làm minh chứng bổ sung nếu nhóm thống nhất; file log cục bộ không tự động được tính là minh chứng đã bàn giao.

Không dùng ảnh minh họa thay cho kết quả chạy thật. Mỗi minh chứng nên có tên gắn với mã test.

## 6. Ghi chú về phạm vi kiểm thử

- TC05 và TC10 tạo dữ liệu trong bộ nhớ của Finance API. Dữ liệu này chỉ tồn tại trong phiên chạy dịch vụ và không chứng minh dữ liệu được lưu bền vững sau khi khởi động lại.
- TC07--TC09 kiểm tra khả năng Portal phản hồi khi một hoặc cả hai dịch vụ phụ thuộc không sẵn sàng.
- Kết quả 10/10 chỉ xác nhận các tình huống được mô tả trong ma trận đã chạy đạt; không đồng nghĩa toàn bộ hệ thống đã được kiểm thử mọi trường hợp.
