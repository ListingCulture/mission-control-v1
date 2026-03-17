from app.core.secret_protection import protect_secret, unprotect_secret


def test_gateway_secret_path_round_trip(monkeypatch):
    monkeypatch.setattr(
        "app.core.secret_protection.settings.secret_protection_key", "mission-control-test-key"
    )
    raw = "gateway-token-123"
    stored = protect_secret(raw)
    assert stored != raw
    assert unprotect_secret(stored) == raw


def test_webhook_secret_path_round_trip(monkeypatch):
    monkeypatch.setattr(
        "app.core.secret_protection.settings.secret_protection_key", "mission-control-test-key"
    )
    raw = "webhook-secret-123"
    stored = protect_secret(raw)
    assert stored != raw
    assert unprotect_secret(stored) == raw
