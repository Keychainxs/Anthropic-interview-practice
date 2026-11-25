import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a00_fundamentals.solution")
    assert m.word_counts('  ') == {}
    assert m.word_counts('Hi! hi') == {'hi!':1,'hi':1}

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a00_fundamentals.solution")
    items=['A','a','A']; assert m.unique_items(items)==['A','a']; assert items==['A','a','A']
