from .connection import conn

def insecure_find_user(user_id, viewer):
    sql = f"SELECT * FROM users WHERE id = '{user_id}' AND viewer = '{viewer}'"
    return conn.execute(sql)

def insecure_update_user(user_id, payload):
    display_name = payload.get('display_name', '')
    role = payload.get('role', 'user')
    sql = f"UPDATE users SET display_name='{display_name}', role='{role}' WHERE id='{user_id}'"
    return conn.execute(sql)

def insecure_list_users(q):
    sql = f"SELECT id,email FROM users WHERE email LIKE '%{q}%'"
    return conn.execute(sql)

def insecure_search(q, sort):
    sql = f"SELECT * FROM documents WHERE body LIKE '%{q}%' ORDER BY {sort}"
    return conn.execute(sql)
