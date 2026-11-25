import importlib

import pytest


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a06_api.solution")
    for s in ['{','{}']:
        with pytest.raises(ValueError): m.active_users(s)

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a06_api.solution")
    assert m.active_users('[null,{"id":true,"name":"X","active":true},{"id":1,"name":"A","active":true},{"id":1,"name":"B","active":true}]')==[{'id':1,'name':'A'}]
