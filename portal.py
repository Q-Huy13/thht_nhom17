"""Portal (cổng 5000) - tích hợp dữ liệu từ Academic API + Finance API."""
import logging, os, re, time, requests
from flask import Flask, jsonify, render_template_string

ACADEMIC_URL = "http://127.0.0.1:5001"   
FINANCE_URL = "http://127.0.0.1:5002"
TIMEOUT = 2  # giây
ID_RE = re.compile(r"^SV\d{3}$")

os.makedirs("logs", exist_ok=True)
logging.basicConfig(filename="logs/portal.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s", encoding="utf-8")
app = Flask(__name__)

def call(name, url):
    t = time.time()
    try:
        r = requests.get(url, timeout=TIMEOUT)
        logging.info("%s GET %s -> %s (%.0f ms)", name, url, r.status_code, (time.time() - t) * 1000)
        return r.status_code, r.json()
    except requests.RequestException as e:
        logging.error("%s GET %s FAILED: %s", name, url, type(e).__name__)
        return None, {"error": "SERVICE_UNAVAILABLE", "message": f"{name} không phản hồi"}

@app.get("/api/portal/<sid>")
def portal(sid):
    if not ID_RE.match(sid):
        return jsonify(error="INVALID_ID", message="Mã SV phải dạng SV001"), 400
    a_code, a = call("Academic", f"{ACADEMIC_URL}/api/students/{sid}")
    f_code, f = call("Finance", f"{FINANCE_URL}/api/fees/{sid}")
    if a_code is None and f_code is None:
        return jsonify(error="ALL_DOWN", message="Cả hai dịch vụ không phản hồi"), 503
    if a_code == 404:
        return jsonify(error="NOT_FOUND", message=f"Không có sinh viên {sid}"), 404
    warnings = []
    student = a if a_code == 200 else None
    fees = f if f_code == 200 else None
    if a_code != 200: warnings.append("Không lấy được thông tin sinh viên (Academic)")
    if f_code == 404: warnings.append("Sinh viên chưa có khoản học phí")
    elif f_code != 200: warnings.append("Không lấy được học phí (Finance)")
    return jsonify(status="partial" if warnings else "ok", student=student, finance=fees, warnings=warnings)

PAGE = """<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Cổng thông tin sinh viên</title>
  <style>
    :root {
      color-scheme: light;
      font-family: "Segoe UI", system-ui, sans-serif;
      color: #172c40;
      background: #f1f5f7;
      --ink: #172c40;
      --muted: #526577;
      --accent: #086457;
      --border: #d9e4e8;
    }
    *, *::before, *::after { box-sizing: border-box; }
    [hidden] { display: none !important; }
    body { margin: 0; }
    .wrap { width: min(100% - 3rem, 64rem); margin-inline: auto; }
    .hero {
      position: relative;
      overflow: hidden;
      isolation: isolate;
      padding: 3.5rem 0 5.5rem;
      color: #fff;
      background: linear-gradient(115deg, #101f36 25%, #143955 72%, #105a57);
    }
    .hero::after {
      content: "";
      position: absolute;
      z-index: -1;
      inset: 0;
      background: repeating-radial-gradient(circle at 85% 65%,
        transparent 0 38px, #b5f7de26 39px 40px, transparent 41px 62px);
      mask-image: linear-gradient(to right, transparent 45%, #000 79%);
    }
    .hero h1 {
      max-width: 15ch;
      margin: 0;
      font-size: clamp(2rem, 6vw, 3.6rem);
      line-height: 1.08;
      letter-spacing: -.045em;
      text-wrap: balance;
    }
    .hero p { margin: 1rem 0 0; color: #dcebed; font-size: 1.08rem; }
    main { position: relative; margin-top: -2.5rem; padding-bottom: 3rem; }
    .lookup, .panel {
      min-width: 0;
      background: #fff;
      border: 1px solid var(--border);
      border-radius: 1rem;
    }
    .lookup {
      padding: clamp(1rem, 4vw, 2rem);
      box-shadow: 0 10px 30px #152d4010;
    }
    label { display: block; margin-bottom: .55rem; font-weight: 700; }
    .fields { display: flex; gap: .75rem; }
    input, button { min-height: 3rem; border-radius: .6rem; font: inherit; }
    input {
      min-width: 0;
      flex: 1;
      padding: .65rem .85rem;
      border: 1px solid #9aacb9;
      color: var(--ink);
      background: #f8fafb;
    }
    input::placeholder { color: var(--muted); }
    button {
      padding: .65rem 1.45rem;
      border: 0;
      background: var(--accent);
      color: #fff;
      font-weight: 700;
      cursor: pointer;
    }
    button:hover:not(:disabled) { background: #074e45; }
    button:disabled { opacity: .7; cursor: wait; }
    input:focus-visible, button:focus-visible { outline: 3px solid #177e70; outline-offset: 3px; }
    .hint { margin: .6rem 0 0; color: var(--muted); font-size: .9rem; }
    .notice {
      margin: .9rem 0 0;
      padding: .75rem 1rem;
      border-radius: .6rem;
      border: 1px solid transparent;
      overflow-wrap: anywhere;
    }
    .notice.error { background: #fff0ee; border-color: #f0c2bb; color: #8b2f25; }
    .notice.warning { background: #fff6e1; border-color: #ebd39c; color: #724911; }
    .notice.loading { background: #eaf2f8; color: #254e6a; }
    .results {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(min(23rem, 100%), 1fr));
      gap: 1rem;
      margin-top: 1rem;
    }
    .panel { padding: clamp(1rem, 4vw, 1.5rem); }
    .panel h2 { margin: 0 0 1rem; font-size: 1.18rem; }
    .student-name { margin: 0 0 .85rem; font-size: 1.65rem; font-weight: 700; }
    dl { margin: 0; }
    .detail {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: .75rem;
      padding: .65rem 0;
      border-bottom: 1px solid var(--border);
    }
    .detail:last-child { border-bottom: 0; }
    dt { color: var(--muted); }
    dd { margin: 0; font-weight: 600; text-align: right; overflow-wrap: anywhere; }
    .balance {
      margin: .8rem 0 0;
      padding: .85rem 1rem;
      border-radius: .65rem;
      background: #e6f4ef;
    }
    .balance dt, .balance dd { color: #075348; }
    .balance dd { margin-top: .25rem; text-align: left; font-size: 1.7rem; font-variant-numeric: tabular-nums; }
    @media (max-width: 38rem) {
      .wrap { width: calc(100% - 2rem); }
      .hero { padding-top: 2.4rem; }
      .fields { flex-direction: column; }
      .detail { flex-wrap: wrap; gap: .25rem .75rem; }
    }
  </style>
</head>
<body>
  <header class="hero">
    <div class="wrap">
      <h1>Cổng thông tin sinh viên</h1>
      <p>Tra cứu hồ sơ và học phí bằng mã sinh viên.</p>
    </div>
  </header>
  <main class="wrap">
    <form id="lookup" class="lookup">
      <label for="sid">Mã sinh viên</label>
      <div class="fields">
        <input id="sid" name="sid" placeholder="Ví dụ: SV002" autocomplete="off"
               autocapitalize="off" spellcheck="false" aria-describedby="hint" required>
        <button id="submit" type="submit">Tra cứu</button>
      </div>
      <p id="hint" class="hint">Mã gồm chữ SV và ba chữ số.</p>
    </form>
    <div id="notice" aria-live="polite"></div>
    <section id="results" class="results" aria-label="Kết quả tra cứu" aria-live="polite" hidden>
      <article id="student" class="panel" hidden>
        <h2>Hồ sơ sinh viên</h2>
        <p id="student-name" class="student-name"></p>
        <dl>
          <div class="detail"><dt>Ngành học</dt><dd id="student-major"></dd></div>
          <div class="detail"><dt>Email</dt><dd id="student-email"></dd></div>
        </dl>
      </article>
      <article id="finance" class="panel" hidden>
        <h2>Thông tin học phí</h2>
        <dl>
          <div class="detail"><dt>Tổng học phí</dt><dd id="fee-total"></dd></div>
          <div class="detail"><dt>Đã nộp</dt><dd id="fee-paid"></dd></div>
          <div class="balance"><dt>Còn nợ</dt><dd id="fee-balance"></dd></div>
        </dl>
      </article>
    </section>
  </main>
  <script>
    const get = id => document.getElementById(id);
    const currency = new Intl.NumberFormat('vi-VN', {style: 'currency', currency: 'VND'});

    function notify(message, variant) {
      const item = document.createElement('p');
      item.className = 'notice ' + variant;
      item.textContent = message;
      get('notice').append(item);
    }

    get('lookup').addEventListener('submit', async event => {
      event.preventDefault();
      const id = get('sid').value.trim();
      const button = get('submit');
      get('notice').replaceChildren();
      get('results').hidden = true;
      get('student').hidden = true;
      get('finance').hidden = true;

      if (!id) {
        notify('Vui lòng nhập mã sinh viên.', 'error');
        get('sid').focus();
        return;
      }

      button.disabled = true;
      notify('Đang tra cứu…', 'loading');
      try {
        const response = await fetch('/api/portal/' + encodeURIComponent(id));
        const data = await response.json();
        get('notice').replaceChildren();
        if (!response.ok) {
          notify('[' + response.status + '] ' + data.message, 'error');
          return;
        }
        if (data.student) {
          get('student-name').textContent = data.student.full_name;
          get('student-major').textContent = data.student.major;
          get('student-email').textContent = data.student.email;
          get('student').hidden = false;
        }
        if (data.finance) {
          get('fee-total').textContent = currency.format(data.finance.total);
          get('fee-paid').textContent = currency.format(data.finance.paid);
          get('fee-balance').textContent = currency.format(data.finance.balance);
          get('finance').hidden = false;
        }
        get('results').hidden = !data.student && !data.finance;
        for (const warning of data.warnings || []) notify(warning, 'warning');
      } catch {
        get('notice').replaceChildren();
        notify('Không thể tải kết quả tra cứu. Vui lòng thử lại.', 'error');
      } finally {
        button.disabled = false;
      }
    });
  </script>
</body>
</html>"""

@app.get("/")
def index():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(port=5000)
