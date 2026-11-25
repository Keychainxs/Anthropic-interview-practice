import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a07_cache.solution")
    c=m.Cache(2); c.put('a','A',0); assert c.get('a',1)=='A'; assert c.get('missing',1) is None

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a07_cache.solution")
    c=m.Cache(2); c.put('a','A',0,2); assert c.get('a',2) is None
