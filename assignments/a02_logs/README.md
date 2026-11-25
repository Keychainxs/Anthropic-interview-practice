# A02 — Log File Analyzer

## Specification
Implement `summarize_logs(text: str) -> dict[str, int]`. Each valid line has format `YYYY-MM-DD LEVEL message` separated by whitespace. Accept INFO, WARN, ERROR only; date must be a real ISO calendar date; message must be nonempty. Ignore invalid lines. Return all three keys even when zero.

## Getting started
Review split(maxsplit=2), datetime.date and validation.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a02_logs.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a02_logs.py -q
uv run python scripts/grade.py a02
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
