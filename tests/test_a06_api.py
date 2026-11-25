import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a06_api.solution")
    assert m.active_users('[{"id":1,"name":" Ana ","active":true},{"id":2,"name":"B","active":false}]')==[{'id':1,'name':'Ana'}]

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a06_api.solution")
    assert m.active_users('[]')==[]
