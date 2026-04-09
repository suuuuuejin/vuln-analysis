import json

def issue_debug_token(email, role):
    header = '{"alg":"none","typ":"JWT"}'
    body = json.dumps({"sub": email, "role": role})
    return f"{header}.{body}."
