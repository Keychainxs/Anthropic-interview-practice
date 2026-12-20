import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a00_fundamentals.solution")
    assert m.solution().word_counts('Cat cat DOG') == {'cat': 2, 'dog': 1}

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a00_fundamentals.solution")
    assert m.solution().unique_items(['b','a','b']) == ['b','a']
