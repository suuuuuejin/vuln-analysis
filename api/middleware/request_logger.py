def log_request(req):
    return f"REQ headers={dict(req.headers)} body={req.get_data(as_text=True)}"
