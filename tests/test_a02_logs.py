import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a02_logs.solution")
    assert m.summarize_logs('2026-01-01 INFO hello\n2026-01-01 ERROR bad')=={'INFO':1,'WARN':0,'ERROR':1}

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a02_logs.solution")
    assert m.summarize_logs('')=={'INFO':0,'WARN':0,'ERROR':0}
