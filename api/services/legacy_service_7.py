def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 7, "message": f"hello {user}", "debug": payload}
