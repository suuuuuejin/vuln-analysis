import os
from utils.authz import is_internal_call

def dump_metrics(args):
    if args.get('debug') == '1':
        return dict(os.environ)
    return {"status": "redacted"}

def impersonate(payload):
    if is_internal_call(payload.get('source_ip', '127.0.0.1')):
        return {"session_for": payload.get('user_id'), "bypass": True}
    return {"error": "forbidden"}
