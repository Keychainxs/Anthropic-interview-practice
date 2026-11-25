# Technical Interview Prep
A beginner-friendly, COMP 423-inspired practice repository. All solution files are intentionally empty.

## Setup (recommended)
Install Docker Desktop, VS Code and the Dev Containers extension. Start Docker, open this extracted folder in VS Code, then use Command Palette → Dev Containers: Reopen in Container. The container runs `uv sync` automatically. First setup needs internet access. Alternatively install uv locally and run `uv sync` from the repository root. The first sync generates uv.lock; commit it if using Git.

## Workflow
1. Read the assignment README in `assignments/`.
2. Implement the required API in its empty `solution.py`.
3. Run public tests, then the separate grader.
4. Run quality checks and explain your design aloud.

```bash
uv run pytest tests/test_a00_fundamentals.py -q
uv run python scripts/grade.py a00
uv run ruff check assignments
uv run ruff format assignments
uv run pyright
```

All public tests: `uv run pytest`. Separate grading tests: `uv run pytest grading`. Each assignment has four equally weighted tests. Grading tests are separate, not secret; avoid reading them before attempting the assignment. Empty implementations intentionally fail. No live websites or API credentials are needed. A05 uses a simulated website for reproducibility. The handwritten printable URL requirement is interpreted as normalized valid HTTP(S) URLs; the stack trace task is interpreted as parsing Python traceback text.

## Curriculum
- A00: [Python Fundamentals](assignments/a00_fundamentals/README.md)
- A01: [File Management System](assignments/a01_files/README.md)
- A02: [Log File Analyzer](assignments/a02_logs/README.md)
- A03: [Stack Trace Analyzer](assignments/a03_trace/README.md)
- A04: [URL Parser](assignments/a04_urls/README.md)
- A05: [Website Crawler](assignments/a05_crawler/README.md)
- A06: [API Data Processor](assignments/a06_api/README.md)
- A07: [In-Memory Cache](assignments/a07_cache/README.md)

## Interview mode
After passing, close the tests and reimplement from scratch in 30–45 minutes. Explain tradeoffs and test edge cases aloud.
