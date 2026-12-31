.PHONY: install install-browsers test smoke api lint typecheck coverage clean

install:
	python3 -m venv .venv
	.venv/bin/python -m pip install -e '.[dev]'
	npm install --ignore-scripts

install-browsers:
	.venv/bin/playwright install chromium

test:
	.venv/bin/pytest

smoke:
	.venv/bin/pytest -m smoke

api:
	.venv/bin/pytest tests/api -q

lint:
	.venv/bin/ruff check src tests
	.venv/bin/ruff format --check src tests

typecheck:
	.venv/bin/mypy src

coverage:
	.venv/bin/pytest --cov=ssa_qa_framework --cov-report=xml:coverage.xml

clean:
	rm -rf artifacts .pytest_cache .coverage coverage.xml

