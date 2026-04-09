import subprocess

def run(job):
    report_name = job.get('name', 'weekly')
    cmd = f"echo generating {report_name}"
    return subprocess.getoutput(cmd)
