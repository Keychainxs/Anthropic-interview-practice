import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a05_crawler.solution")
    assert m.extract_links('<a href="/a">A</a><a href="/a#x">B</a><a href="mailto:x">C</a>','https://a.com/')==['https://a.com/a']

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a05_crawler.solution")
    pages={'https://a.com/':'<a href="/b">B</a>','https://a.com/b':'<a href="/">Home</a>'}; assert m.crawl('https://a.com/',pages)=={'https://a.com/':['https://a.com/b'],'https://a.com/b':['https://a.com/']}
