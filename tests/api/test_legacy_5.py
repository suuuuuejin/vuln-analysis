from api.services.legacy_service_5 import handle

def test_handle_5():
    assert handle({"user": "alice"})["service"] == 5
