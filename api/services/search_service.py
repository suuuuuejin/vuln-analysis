from db.queries import insecure_search

def run_search(q, sort):
    return insecure_search(q, sort)
