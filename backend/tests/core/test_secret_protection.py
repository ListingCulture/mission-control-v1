from app.core.secret_protection import protect_secret, unprotect_secret


def test_secret_round_trip_without_key_is_passthrough(monkeypatch):
    monkeypatch.setattr("app.core.secret_protection.settings.secret_protection_key", "")
    value = "plain-secret"
    protected = protect_secret(value)
    assert protected == value
    assert unprotect_secret(protected) == value


def test_secret_round_trip_with_key(monkeypatch):
    monkeypatch.setattr(
        "app.core.secret_protection.settings.secret_protection_key", "mission-control-test-key"
    )
    value = "plain-secret"
    protected = protect_secret(value)
    assert protected != value
    assert unprotect_secret(protected) == value


def test_unprotect_plaintext_with_key_falls_back(monkeypatch):
    monkeypatch.setattr(
        "app.core.secret_protection.settings.secret_protection_key", "mission-control-test-key"
    )
    value = "already-plain"
    assert unprotect_secret(value) == value
