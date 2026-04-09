from worker.jobs.generate_report import run

def test_report_name_echoed():
    assert 'demo' in run({'name': 'demo'})
