import importlib

import pytest


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a07_cache.solution")
    c=m.Cache(2); c.put('a','A',0); c.put('b','B',0); c.get('a',1); c.put('c','C',2); assert c.get('b',2) is None; assert c.get('a',2)=='A'

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a07_cache.solution")
    with pytest.raises(ValueError): m.Cache(0)
    c=m.Cache(1); c.put('a','A',0,1); c.put('b','B',1); assert c.get('b',1)=='B'; c.put('b','new',2,0); assert c.get('b',2) is None
