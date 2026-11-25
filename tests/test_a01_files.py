import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a01_files.solution")
    p=tmp_path/'nested'/'a.txt'; m.create_file(p,'hello'); assert m.read_file(p)=='hello'

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a01_files.solution")
    (tmp_path/'a').write_bytes(b'x'); (tmp_path/'b').write_bytes(b'x'); assert m.find_duplicates(tmp_path)==[['a','b']]
