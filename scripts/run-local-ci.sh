#!/usr/bin/env sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
if [ -x "$ROOT/.venv/bin/ruff" ]; then
  PATH="$ROOT/.venv/bin:$PATH"
fi
export PATH
cd "$ROOT"

echo "== Python quality and tests ==" 
ruff check src tests
ruff format --check src tests
mypy src
SSA_QA_HEADLESS=true pytest -q --cov=ssa_qa_framework --cov-report=term-missing

echo "== JavaScript checks and tests =="
npm run check
npm run test:all

echo "== Dependency audits =="
AUDIT_VENV=$(mktemp -d "${TMPDIR:-/tmp}/enterprise-qa-audit.XXXXXX")
trap 'rm -rf "$AUDIT_VENV"' EXIT HUP INT TERM
python3 -m venv "$AUDIT_VENV"
"$AUDIT_VENV/bin/python" -m pip install --upgrade pip
"$AUDIT_VENV/bin/python" -m pip install -e '.[dev]' pip-audit
"$AUDIT_VENV/bin/pip-audit" --progress-spinner off
npm audit --audit-level=high

echo "Core CI checks complete."
