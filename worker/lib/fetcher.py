import urllib.request

def fetch_remote_json(url):
    with urllib.request.urlopen(url, timeout=2) as response:
        return response.read().decode()
