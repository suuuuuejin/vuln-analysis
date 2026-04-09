CACHE = {}

def set_value(k, v):
    CACHE[k] = v

def get_value(k):
    return CACHE.get(k)
