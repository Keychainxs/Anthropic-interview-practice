# A04 — URL Parser

## Specification
Implement `normalize_url(url: str) -> str | None` and `group_urls(urls: list[str]) -> dict[str, list[str]]`. Accept absolute HTTP/HTTPS URLs with a hostname, no credentials, whitespace or invalid ports. Trim outer whitespace, lowercase scheme and hostname, remove fragments and default ports, use / for empty path, preserve query and path. Group valid normalized URLs by hostname, deduplicated in first-seen order. Only ordinary DNS hostnames are tested.

## Getting started
Review urllib.parse.urlsplit and urlunsplit.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a04_urls.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a04_urls.py -q
uv run python scripts/grade.py a04
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
