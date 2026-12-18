import pytest, requests
BASE = "http://127.0.0.1:8080"

@pytest.fixture
def base():
    return BASE

@pytest.fixture
def session():
    def _login(login, password):
        s = requests.Session()
        s.post(f"{BASE}/login", data={"login": login, "password": password}, timeout=5)
        return s
    return _login
