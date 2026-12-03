#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
export PATH="$PWD/.venv/bin:$PATH"
test -x .venv/bin/python
ruff check .
ruff format --check .
mypy
python -m pytest --cov=infrascan --cov-report=term-missing
bandit -r src
pip-audit
