def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 10, "message": f"hello {user}", "debug": payload}
