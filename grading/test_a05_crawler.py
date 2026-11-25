import importlib


def test_case_1(tmp_path):
    m = importlib.import_module("assignments.a05_crawler.solution")
    pages={'https://a.com/':'<a href="/missing">M</a><a href="/b">B</a><a href="https://b.com/">X</a>','https://a.com/b':'','https://b.com/':''}; assert list(m.crawl('https://a.com/',pages,2))==['https://a.com/','https://a.com/b']

def test_case_2(tmp_path):
    m = importlib.import_module("assignments.a05_crawler.solution")
    assert m.crawl('https://a.com/',{'https://a.com/':''},0)=={}; assert m.extract_links('<img src="/x"><a href="?q=1">Q</a>','https://a.com/p')==['https://a.com/p?q=1']
