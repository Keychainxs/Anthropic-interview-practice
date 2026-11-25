# A00 — Python Fundamentals

## Specification
Implement `word_counts(text: str) -> dict[str, int]` and `unique_items(items: list[str]) -> list[str]`. Split text on whitespace, lowercase words, preserve punctuation. Return counts. For unique_items preserve first occurrence and case. Do not mutate inputs.

## Getting started
Review str.split, dictionaries and sets.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a00_fundamentals.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a00_fundamentals.py -q
uv run python scripts/grade.py a00
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
