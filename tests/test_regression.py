import requests

PAYLOAD = "<script>alert(1)</script>"


def test_sqli_login(base):
    s = requests.Session()
    s.post(f"{base}/login", data={"login": "admin' --", "password": "x"}, timeout=5)
    r = s.get(f"{base}/documents", timeout=5)
    assert "Мої документи" not in r.text


def test_cmd_injection_admin_ping(base):
    r = requests.get(f"{base}/admin/ping", params={"host": "127.0.0.1; id"}, timeout=5)
    assert "uid=" not in r.text


def test_reflected_xss_search(base):
    r = requests.get(f"{base}/search", params={"q": PAYLOAD}, timeout=5)
    assert PAYLOAD not in r.text


def test_stored_xss_comment(session, base):
    s = session("kovalenko", "koval-2026")
    s.post(f"{base}/comment/2", data={"text": PAYLOAD}, timeout=5)
    r = s.get(f"{base}/document/2", timeout=5)
    assert PAYLOAD not in r.text


def test_reflected_xss_error_pages(base):
    r_download = requests.get(f"{base}/download", params={"name": PAYLOAD}, timeout=5)
    r_fetch = requests.get(f"{base}/fetch", params={"url": "x" + PAYLOAD}, timeout=5)
    assert PAYLOAD not in r_download.text
    assert PAYLOAD not in r_fetch.text
