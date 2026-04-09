from api.services.legacy_service_4 import handle

def test_handle_4():
    assert handle({"user": "alice"})["service"] == 4
