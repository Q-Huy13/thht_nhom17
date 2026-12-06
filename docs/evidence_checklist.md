# Hướng dẫn thu thập minh chứng kiểm thử – Thành viên C

Dự án: Topic 04 – REST API & Portal  
Nhánh: `feature/khanh`  
File kiểm thử: `test_demo.py`

## 1. Mục đích

Thư mục `evidence/` lưu ảnh chụp và nhật ký chạy kiểm thử để chứng minh các test case trong `docs/test_matrix.md` đã được thực hiện. Chỉ đưa vào đây minh chứng thật được chụp từ máy chạy dự án; không tự tạo hoặc chỉnh sửa kết quả kiểm thử.

## 2. Các minh chứng hiện có

| Tên file thực tế | Nội dung |
|---|---|
| `01_test_all_10_pass.png` | Ảnh cửa sổ PowerShell chạy `python .\test_demo.py`, thể hiện tổng kết 10/10 PASS |
| `02_tc07_finance_down.png` | Kết quả TC07: Finance dừng, Academic còn hoạt động, Portal trả partial |
| `03_tc08_both_services_down.png` | Kết quả TC08: cả hai API dừng, Portal trả 503 |
| `04_tc09_academic_down.png` | Kết quả TC09: Academic dừng, Finance hoạt động, Portal trả partial |
| `05_tc10_post_get.png` | Kết quả TC10: POST tạo khoản phí và GET đọc lại đúng dữ liệu |
| `test_run_10_cases.txt` | File ghi lại kết quả chạy 10 test case |

Các minh chứng chưa có trong danh sách file đã kiểm tra:

- `06_git_status.png`: chưa có ảnh chụp `git status`.
- Ảnh Postman: chưa có trong thư mục `evidence/`.
- Ảnh riêng cho TC11: chưa có vì TC11 chưa thực hiện.

Nếu một ảnh chụp đủ rõ để chứng minh nhiều test case thì không cần chụp trùng lặp.

## 3. Cách lưu kết quả chạy thành file log

Mở PowerShell tại thư mục gốc dự án và chạy:

```powershell
python .\test_demo.py 2>&1 | Tee-Object -FilePath .\evidence\test_run_10_cases.txt
```

Sau khi chạy xong, kiểm tra log:

```powershell
Test-Path .\evidence\test_run_10_cases.txt
Get-Content .\evidence\test_run_10_cases.txt -Tail 35
```

Log là minh chứng bổ sung. Vẫn nên chụp ảnh màn hình phần tổng kết 10/10 PASS để đưa vào báo cáo hoặc slide.

## 4. Quy tắc chụp ảnh

1. Chụp trực tiếp màn hình PowerShell hoặc ứng dụng đang chạy.
2. Giữ lại tên test case và kết quả PASS/FAIL trong ảnh.
3. Không cắt mất phần thể hiện test case hoặc tổng kết.
4. Không sửa nội dung ảnh để biến FAIL thành PASS.
5. Đặt tên ảnh theo nội dung thực tế và lưu trong `evidence/`.

## 5. Kiểm tra trước khi bàn giao

Tại thư mục gốc dự án, chạy:

```powershell
Get-ChildItem .\evidence
git status --short --untracked-files=all
```

Đối chiếu các ảnh/log thực tế đã có với danh sách ở mục 2. Test case nào chưa có ảnh thì không ghi trong báo cáo là đã có ảnh minh chứng riêng. Ma trận kiểm thử hiện ghi nhận 10 test case đã PASS; TC11 và các kiểm thử biên bổ sung vẫn là đề xuất/chưa chạy, không được tính vào kết quả 10/10.
