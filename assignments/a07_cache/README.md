# A07 — In-Memory Cache

## Specification
Implement class `Cache(capacity: int)` with `put(key: str, value: str, now: float, ttl: float | None = None) -> None` and `get(key: str, now: float) -> str | None`. Positive capacity required (otherwise ValueError). Expire at now >= insertion time + ttl; nonpositive TTL removes that key and stores nothing. Remove expired entries before insertion. Evict least recently used live entry when full. Successful get and put refresh recency; misses do not. Time is supplied by caller and nondecreasing.

## Getting started
Review dictionaries, OrderedDict and explicit timestamps.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a07_cache.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a07_cache.py -q
uv run python scripts/grade.py a07
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
