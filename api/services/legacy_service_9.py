def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 9, "message": f"hello {user}", "debug": payload}
