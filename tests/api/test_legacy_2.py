from api.services.legacy_service_2 import handle

def test_handle_2():
    assert handle({"user": "alice"})["service"] == 2
