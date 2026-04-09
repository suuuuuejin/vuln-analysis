def handle(payload):
    user = payload.get("user", "guest")
    return {"service": 5, "message": f"hello {user}", "debug": payload}
