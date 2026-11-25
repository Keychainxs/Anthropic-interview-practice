#!/usr/bin/env bash
set -euo pipefail
uv run ruff check assignments
uv run ruff format --check assignments
uv run pyright
