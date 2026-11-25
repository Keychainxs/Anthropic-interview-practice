import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a03_trace.solution")
    s='Traceback (most recent call last):\n  File "app.py", line 3, in main\n    run()\nValueError: bad'; assert m.parse_trace(s)=={'frames':[{'file':'app.py','line':3,'function':'main'}],'exception':'ValueError','message':'bad'}

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a03_trace.solution")
    assert m.parse_trace('')=={'frames':[],'exception':None,'message':''}
