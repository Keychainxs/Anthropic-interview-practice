import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a02_logs.solution")
    assert m.summarize_logs('2026-02-30 INFO bad\n2026-01-01 DEBUG x\n2026-01-01 WARN')=={'INFO':0,'WARN':0,'ERROR':0}

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a02_logs.solution")
    assert m.summarize_logs('2026-01-01   WARN  hello world\n2026-01-02 WARN again')=={'INFO':0,'WARN':2,'ERROR':0}
