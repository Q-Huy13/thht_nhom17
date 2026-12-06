"""Kiểm thử tích hợp tự động cho Academic API, Finance API và Portal."""
import subprocess
import sys
import time
import requests

P = "http://127.0.0.1:5000/api/portal/"
FINANCE = "http://127.0.0.1:5002"
results = []
procs = {}

def start(name):
    return subprocess.Popen([sys.executable, name + ".py"])

def check(name, cond, detail=""):
    results.append(bool(cond))
    print(("PASS" if cond else "FAIL"), "-", name, detail)

def wait_service(url, process, timeout=10):
    """Đợi dịch vụ sẵn sàng, đồng thời kiểm tra tiến trình có bị dừng không."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        if process.poll() is not None:
            return False
        try:
            if requests.get(url, timeout=1).status_code == 200:
                return True
        except requests.RequestException:
            pass
        time.sleep(0.2)
    return False

try:
    # Khởi động ba dịch vụ
    for name in ("academic_api", "finance_api", "portal"):
        procs[name] = start(name)

    ready = (
        wait_service("http://127.0.0.1:5001/health", procs["academic_api"])
        and wait_service(FINANCE + "/health", procs["finance_api"])
        and wait_service("http://127.0.0.1:5000/", procs["portal"])
    )
    if not ready:
        raise RuntimeError("Không thể khởi động đầy đủ ba dịch vụ.")

    # TC01: Tra cứu sinh viên và học phí thành công
    r = requests.get(P + "SV002", timeout=5)
    check("TC01 Thành công (200, status ok)",
          r.status_code == 200 and r.json()["status"] == "ok", r.text[:80])

    # TC02: Sinh viên không tồn tại
    r = requests.get(P + "SV999", timeout=5)
    check("TC02 Không tìm thấy (404)", r.status_code == 404)

    # TC03: Mã sinh viên không hợp lệ
    r = requests.get(P + "abc", timeout=5)
    check("TC03 Mã không hợp lệ (400)", r.status_code == 400)

    # TC04: Có sinh viên nhưng chưa có học phí
    r = requests.get(P + "SV008", timeout=5)
    check("TC04 Có SV nhưng chưa có phí (partial)",
          r.status_code == 200 and r.json()["status"] == "partial")

    # TC05: Tạo khoản học phí hợp lệ
    r = requests.post(
        FINANCE + "/api/fees/SV006",
        json={"term": "HK1-2026", "amount": 9000000},
        timeout=5
    )
    check("TC05 POST tạo phí (201)", r.status_code == 201)

    # TC06: Tạo khoản học phí với dữ liệu không hợp lệ
    r = requests.post(
        FINANCE + "/api/fees/SV006",
        json={"amount": -1},
        timeout=5
    )
    check("TC06 POST body sai (400)", r.status_code == 400)

    # TC10: POST tạo học phí và GET kiểm tra dữ liệu vừa tạo
    r_post = requests.post(
        FINANCE + "/api/fees/SV010",
        json={"term": "HK2-2026", "amount": 7500000},
        timeout=5
    )
    r_get = requests.get(FINANCE + "/api/fees/SV010", timeout=5)
    data = r_get.json() if r_get.status_code == 200 else {}
    exists = any(
        fee.get("term") == "HK2-2026" and fee.get("amount") == 7500000
        for fee in data.get("fees", [])
    )
    check("TC10 POST rồi GET xác nhận học phí",
          r_post.status_code == 201 and r_get.status_code == 200 and exists)




    # TC11: Finance timeout -> Portal xử lý lỗi và trả partial.
    import portal as portal_module
    from unittest.mock import patch
    import requests as requests_lib

    original_get = portal_module.requests.get

    def simulate_finance_timeout(url, *args, **kwargs):
        if "127.0.0.1:5002" in url:
            raise requests_lib.Timeout("Simulated Finance timeout")
        return original_get(url, *args, **kwargs)

    try:
        with patch.object(
            portal_module.requests,
            "get",
            side_effect=simulate_finance_timeout
        ):
            with portal_module.app.test_client() as client:
                response = client.get("/api/portal/SV002")

        data = response.get_json() or {}

        check(
            "TC11 Finance timeout -> Portal trả partial",
            response.status_code == 200
            and data.get("status") == "partial"
            and data.get("student") is not None
            and data.get("finance") is None
            and any("Finance" in warning
                    for warning in data.get("warnings", [])),
            f"HTTP={response.status_code}; response={data}"
        )
    except Exception as e:
        check(
            "TC11 Finance timeout -> Portal trả partial",
            False,
            f"Lỗi kiểm thử: {e}"
        )


    # TC12: Kiểm tra các mã sinh viên biên.
    boundary_cases = [
        ("SV000", 404, "Đúng định dạng nhưng không tồn tại"),
        ("SV1", 400, "Thiếu chữ số"),
        ("sv001", 400, "Chữ thường"),
        ("SV@01", 400, "Có ký tự đặc biệt"),
        ("", 404, "Không có mã sinh viên trên URL"),
    ]

    for sid, expected_status, description in boundary_cases:
        url = P + sid if sid else "http://127.0.0.1:5000/api/portal/"
        response = requests.get(url, timeout=5)

        check(
            f"TC12 {description}",
            response.status_code == expected_status,
            f"ID={sid!r}; mong đợi={expected_status}; "
            f"thực tế={response.status_code}"
        )


    # Dừng Finance để kiểm tra khả năng xử lý lỗi của Portal
    procs["finance_api"].terminate()
    procs["finance_api"].wait(timeout=5)
    time.sleep(0.5)

    # TC07: Finance dừng, Academic vẫn hoạt động
    r = requests.get(P + "SV001", timeout=5)
    d = r.json()
    check("TC07 Finance sập -> partial, vẫn có thông tin SV",
          r.status_code == 200 and d["status"] == "partial" and d["student"])

    # Dừng Academic
    procs["academic_api"].terminate()
    procs["academic_api"].wait(timeout=5)
    time.sleep(0.5)

    # TC08: Cả hai dịch vụ đều dừng
    r = requests.get(P + "SV001", timeout=5)
    check("TC08 Cả hai sập (503)", r.status_code == 503)

    # Khởi động lại Finance, giữ Academic ở trạng thái dừng
    procs["finance_api"] = start("finance_api")
    finance_ready = wait_service(
        FINANCE + "/health", procs["finance_api"]
    )

    # TC09: Academic dừng nhưng Finance hoạt động
    if finance_ready:
        r = requests.get(P + "SV001", timeout=5)
        d = r.json()
        check("TC09 Academic sập -> partial, vẫn có học phí",
              r.status_code == 200
              and d["status"] == "partial"
              and d["student"] is None
              and d["finance"] is not None)
    else:
        check("TC09 Academic sập -> partial, vẫn có học phí", False,
              "Không khởi động lại được Finance")

finally:
    # Đảm bảo các tiến trình do script tạo ra được dừng
    for process in procs.values():
        if process.poll() is None:
            process.terminate()
    for process in procs.values():
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()

print(f"\n{sum(results)}/{len(results)} test đạt")
