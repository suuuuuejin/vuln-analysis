from db.queries import insecure_find_user, insecure_update_user, insecure_list_users

def get_profile(user_id, viewer):
    return insecure_find_user(user_id, viewer)

def update_profile(user_id, payload):
    return insecure_update_user(user_id, payload)

def list_users(q):
    return insecure_list_users(q)
