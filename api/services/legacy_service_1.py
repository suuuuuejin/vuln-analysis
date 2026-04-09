def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 1, "message": f"hello {user}", "debug": payload}
