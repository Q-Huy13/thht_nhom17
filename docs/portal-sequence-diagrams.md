# Sơ đồ tuần tự của Portal

## B01 — Tra cứu sinh viên thành công

```mermaid
sequenceDiagram
    participant B as Trình duyệt
    participant P as Portal (5000)
    participant A as Academic (5001)
    participant F as Finance (5002)
    B->>P: GET /api/portal/SV002
    P->>P: Kiểm tra định dạng mã sinh viên
    P->>A: GET /api/students/SV002
    A-->>P: 200 OK, hồ sơ sinh viên
    P->>F: GET /api/fees/SV002
    F-->>P: 200 OK, dữ liệu học phí
    P-->>B: 200 OK, status = ok
    Note over B: Hiển thị hồ sơ và học phí
```

## B05 — Finance tắt

```mermaid
sequenceDiagram
    participant B as Trình duyệt
    participant P as Portal (5000)
    participant A as Academic (5001)
    participant F as Finance (5002)
    B->>P: GET /api/portal/SV002
    P->>P: Kiểm tra định dạng mã sinh viên
    P->>A: GET /api/students/SV002
    A-->>P: 200 OK, hồ sơ sinh viên
    P--xF: GET /api/fees/SV002
    Note over P,F: Kết nối thất bại vì Finance đã dừng
    P->>P: Ghi lỗi kết nối và thêm cảnh báo
    P-->>B: 200 OK, status = partial, finance = null
    Note over B: Hiển thị hồ sơ và cảnh báo học phí
```

## B03 — Không tìm thấy sinh viên

```mermaid
sequenceDiagram
    participant B as Trình duyệt
    participant P as Portal (5000)
    participant A as Academic (5001)
    participant F as Finance (5002)
    B->>P: GET /api/portal/SV999
    P->>P: Kiểm tra định dạng mã sinh viên
    P->>A: GET /api/students/SV999
    A-->>P: 404, không có sinh viên
    P->>F: GET /api/fees/SV999
    F-->>P: 404, chưa có khoản phí
    P-->>B: 404 Not Found, error = NOT_FOUND
    Note over B: Hiển thị thông báo không tìm thấy sinh viên
```

Trong B03, Portal gọi cả hai API trước khi xử lý kết quả. Phản hồi 404 từ Academic quyết định kết quả cuối cùng của Portal.
