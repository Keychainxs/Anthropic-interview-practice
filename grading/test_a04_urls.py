import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a04_urls.solution")
    for s in ['ftp://a.com','/x','https://','https://a.com:bad','https://u:p@a.com','https://a.com/a b']: assert m.normalize_url(s) is None

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a04_urls.solution")
    assert m.normalize_url(' http://A.com:8080/x?q=1#f ')=='http://a.com:8080/x?q=1'
