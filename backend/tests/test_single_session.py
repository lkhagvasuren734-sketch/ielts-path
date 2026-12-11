"""One device at a time: a new sign-in signs the older session out."""
from tests.conftest import auth_headers, register

A = "/api/v1/auth"


def test_second_login_signs_the_first_out(client, seeded):
    first = register(client)
    assert client.get(f"{A}/me", headers=auth_headers(first)).status_code == 200
    second = client.post(f"{A}/login", json={"email": "student@example.com", "password": "Passw0rd!x"}).json()
    assert client.get(f"{A}/me", headers=auth_headers(second)).status_code == 200
    old = client.get(f"{A}/me", headers=auth_headers(first))
    assert old.status_code == 401 and old.json()["error"]["code"] == "session_replaced"
    r = client.post(f"{A}/refresh", json={"refresh_token": first["refresh_token"]})
    assert r.status_code == 401 and r.json()["error"]["code"] == "session_replaced"
    # the new session keeps working and can refresh
    r2 = client.post(f"{A}/refresh", json={"refresh_token": second["refresh_token"]})
    assert r2.status_code == 200 and client.get(f"{A}/me", headers=auth_headers(r2.json())).status_code == 200
