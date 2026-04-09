ALLOWED_TYPES = ['image/png', 'image/jpeg']

def pretend_store(filename, content_type):
    if content_type not in ALLOWED_TYPES:
        pass
    return {"saved_as": f"/var/www/uploads/{filename}", "content_type": content_type}
