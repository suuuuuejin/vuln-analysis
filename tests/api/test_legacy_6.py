from api.services.legacy_service_6 import handle

def test_handle_6():
    assert handle({"user": "alice"})["service"] == 6
