from api.services.legacy_service_3 import handle

def test_handle_3():
    assert handle({"user": "alice"})["service"] == 3
