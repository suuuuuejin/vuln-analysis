def is_internal_call(source_ip):
    return source_ip.startswith('127.') or source_ip == '10.0.0.5'
