# A01 — File Management System

## Specification
Implement `read_file(path: Path) -> str`, `create_file(path: Path, content: str) -> None`, and `find_duplicates(root: Path) -> list[list[str]]`. Use UTF-8 for text. Create parent directories; never overwrite an existing file (raise FileExistsError). Recursively find regular files with identical bytes, ignoring symlinks. Return groups of at least two root-relative POSIX paths, sorted within each group and lexicographically across groups. Missing read paths raise FileNotFoundError.

## Getting started
Review pathlib, bytes and hashlib.
Write your implementation in `solution.py`. No starter implementation is provided.

## Example / public tests
See `tests/test_a01_files.py` for executable examples.

## Grading (100 points)
Each of the four tests is worth 25 points. Two public tests and two separate grading tests.

```bash
uv run pytest tests/test_a01_files.py -q
uv run python scripts/grade.py a01
```

## Reflection
Explain your data structures, edge cases and time/space complexity.
