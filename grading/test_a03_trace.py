import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a03_trace.solution")
    s='Traceback (most recent call last):\n  File "a.py", line 1, in <module>\n  File "b.py", line 9, in f\nKeyError: a:b'; result=m.parse_trace(s); assert [f['function'] for f in result['frames']]==['<module>','f']; assert result['message']=='a:b'

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a03_trace.solution")
    assert m.parse_trace('Traceback (most recent call last):\nRuntimeError')['exception']=='RuntimeError'
