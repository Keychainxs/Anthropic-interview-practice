# A03 — Stack Trace Analyzer

## Specification
Implement `parse_trace(text: str) -> dict`. Parse a single Python traceback. Return `frames` (list of dictionaries with `file`, integer `line`, `function` in original outer-to-inner order), `exception` (string or None), and `message` (string). Frame lines follow `  File "path", line N, in function`. Ignore source lines. The last nonblank unindented line after the traceback header/frames is the exception, split on first colon; trim message. If absent return None and empty message. No chained tracebacks required.

## Getting started
Review regular expressions and split with maxsplit.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a03_trace.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a03_trace.py -q
uv run python scripts/grade.py a03
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
