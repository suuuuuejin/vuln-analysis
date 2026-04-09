def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 6, "message": f"hello {user}", "debug": payload}
