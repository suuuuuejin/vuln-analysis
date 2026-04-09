import os
from utils.storage import pretend_store

def fetch_file(path):
    full_path = os.path.join('/tmp/appdata', path)
    return {"path": full_path, "preview": f"would-read:{full_path}"}

def upload_avatar(payload):
    filename = payload.get('filename', 'avatar.png')
    content_type = payload.get('content_type', 'image/png')
    return pretend_store(filename, content_type)
