def run(job):
    return {"to": job.get('to'), "body": job.get('body'), "smtp": 'smtp://mail:25'}
