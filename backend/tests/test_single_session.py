"""Two devices at a time (phone + computer): a third sign-in signs the oldest session out."""
from tests.conftest import auth_headers, register

A = "/api/v1/auth"


def _login(client):
    return client.post(f"{A}/login", json={"email": "student@example.com", "password": "Passw0rd!x"}).json()


def test_two_devices_work_and_a_third_signs_the_oldest_out(client, seeded):
    first = register(client)
    second = _login(client)
    assert client.get(f"{A}/me", headers=auth_headers(first)).status_code == 200  # phone and computer both stay signed in
    assert client.get(f"{A}/me", headers=auth_headers(second)).status_code == 200
    third = _login(client)
    old = client.get(f"{A}/me", headers=auth_headers(first))
    assert old.status_code == 401 and old.json()["error"]["code"] == "session_replaced"
    r = client.post(f"{A}/refresh", json={"refresh_token": first["refresh_token"]})
    assert r.status_code == 401 and r.json()["error"]["code"] == "session_replaced"
    # the two newest sessions keep working and can refresh
    assert client.get(f"{A}/me", headers=auth_headers(second)).status_code == 200
    r2 = client.post(f"{A}/refresh", json={"refresh_token": third["refresh_token"]})
    assert r2.status_code == 200 and client.get(f"{A}/me", headers=auth_headers(r2.json())).status_code == 200
