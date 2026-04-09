def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 3, "message": f"hello {user}", "debug": payload}
