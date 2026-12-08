from types import SimpleNamespace

import app


def test_missing_password(monkeypatch):
    fake_users = SimpleNamespace(find_one=lambda query: {"Username": "Paheter"})
    monkeypatch.setattr(app, "users", fake_users)

    result = app.verify_user("Paheter", "secret")

    assert result is False
