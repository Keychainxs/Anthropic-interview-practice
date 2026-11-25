import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a04_urls.solution")
    assert m.normalize_url('HTTPS://Example.com:443#top')=='https://example.com/'

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a04_urls.solution")
    assert m.group_urls(['https://a.com','https://a.com/#x','http://b.com/x'])=={'a.com':['https://a.com/'],'b.com':['http://b.com/x']}
