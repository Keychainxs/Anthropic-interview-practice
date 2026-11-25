# A05 — Website Crawler

## Specification
Implement `extract_links(html: str, base_url: str) -> list[str]` and `crawl(start_url: str, pages: dict[str, str], max_pages: int = 10) -> dict[str, list[str]]`. Extract anchor hrefs only, resolve relative links, normalize as in A04, ignore non-HTTP(S), deduplicate in document order. Crawl breadth-first on the starting hostname only. Use the supplied dictionary as an offline website; missing pages are skipped and do not count toward max_pages. Return visited page URLs mapped to all extracted valid links (including external links). Visit each page once; nonpositive limit returns empty. Start URL is valid.

## Getting started
Review HTMLParser, urljoin, deque and sets. You may reuse A04.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a05_crawler.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a05_crawler.py -q
uv run python scripts/grade.py a05
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
