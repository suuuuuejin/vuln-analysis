from lib.fetcher import fetch_remote_json

def run(job):
    return fetch_remote_json(job.get('url', 'http://localhost:8080/debug'))
