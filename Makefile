.PHONY: install install-browsers test smoke api lint typecheck coverage report clean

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

report:
	allure generate artifacts/allure-results -o artifacts/allure-report --clean

clean:
	rm -rf artifacts allure-results allure-report .pytest_cache .coverage coverage.xml

