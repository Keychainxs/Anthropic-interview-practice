"""Run public and grading tests; score each passing test equally."""
import argparse
from pathlib import Path
import pytest

class Score:
    def __init__(self):
        self.passed = 0
        self.total = 0
    def pytest_collection_finish(self, session):
        self.total = len(session.items)
    def pytest_runtest_logreport(self, report):
        if report.when == "call" and report.passed:
            self.passed += 1

parser = argparse.ArgumentParser()
parser.add_argument("assignment", choices=[f"a{i:02}" for i in range(8)])
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
paths = [str(p) for folder in ("tests", "grading") for p in (root / folder).glob(f"test_{args.assignment}_*.py")]
score = Score()
code = pytest.main(["-q", "-c", str(root / "pyproject.toml"), *paths], plugins=[score])
print(f"Score: {score.passed * 25}/100 ({score.passed}/{score.total} tests passed)")
raise SystemExit(code)
