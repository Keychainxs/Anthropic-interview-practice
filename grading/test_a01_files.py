import importlib

import pytest


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a01_files.solution")
    p=tmp_path/'a'; m.create_file(p,'first');
    with pytest.raises(FileExistsError): m.create_file(p,'second')
    assert p.read_text()=='first'

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a01_files.solution")
    (tmp_path/'sub').mkdir(); (tmp_path/'sub'/'a').write_bytes(b'\xff'); (tmp_path/'b').write_bytes(b'\xff'); (tmp_path/'c').write_bytes(b'other'); assert m.find_duplicates(tmp_path)==[['b','sub/a']]
    with pytest.raises(FileNotFoundError): m.read_file(tmp_path/'missing')
