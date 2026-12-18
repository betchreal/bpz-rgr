import requests

def test_cmd_injection_admin_ping(base):
    r = requests.get(f"{base}/admin/ping", params={"host": "127.0.0.1; id"}, timeout=5)
    assert "uid=" not in r.text
