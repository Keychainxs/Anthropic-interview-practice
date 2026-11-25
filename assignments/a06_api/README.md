# A06 — API Data Processor

## Specification
Implement `active_users(payload: str) -> list[dict]`. Input is JSON containing a list of records. Return records containing only integer `id` (not bool) and nonblank string `name` (trimmed), where `active` is exactly true. Skip invalid records. Keep first valid record for each id; preserve order. Malformed JSON or non-list root raises ValueError.

## Getting started
Review json.loads, isinstance and sets.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a06_api.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a06_api.py -q
uv run python scripts/grade.py a06
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
