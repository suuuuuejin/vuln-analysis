from api.services.auth_service import reset_password

def test_reset_password_is_predictable():
    result = reset_password({"email": "a@b.com"})
    assert len(result['reset_code']) == 8
