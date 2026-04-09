from api.services.legacy_service_1 import handle

def test_handle_1():
    assert handle({"user": "alice"})["service"] == 1
