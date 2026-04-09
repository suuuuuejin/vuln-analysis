from api.services.search_service import run_search

def test_search_returns_sql_string():
    result = run_search("bob", "id desc")
    assert 'executed' in result
