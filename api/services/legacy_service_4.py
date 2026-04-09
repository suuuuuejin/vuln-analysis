def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 4, "message": f"hello {user}", "debug": payload}
