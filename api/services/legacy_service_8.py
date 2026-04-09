def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 8, "message": f"hello {user}", "debug": payload}
