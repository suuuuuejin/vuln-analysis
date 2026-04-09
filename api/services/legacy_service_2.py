def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 2, "message": f"hello {user}", "debug": payload}
