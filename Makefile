VENV := .venv
PY := $(VENV)/bin/python

.DEFAULT_GOAL := help
.PHONY: help setup data lint format test clean

help: ## List available targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-8s %s\n", $$1, $$2}'

setup: ## Create .venv, install the package with dev tools, enable nbstripout
	test -d $(VENV) || python3 -m venv $(VENV)
	$(PY) -m pip install --upgrade pip
	$(PY) -m pip install -e ".[dev]"
	$(VENV)/bin/nbstripout --install

data: ## Download and verify the raw dataset into data/raw/
	$(PY) -m churn.data

lint: ## Check code style and formatting (no changes)
	$(VENV)/bin/ruff check .
	$(VENV)/bin/ruff format --check .

format: ## Fix lint issues and format code
	$(VENV)/bin/ruff check --fix .
	$(VENV)/bin/ruff format .

test: ## Run the test suite
	$(VENV)/bin/pytest -q

clean: ## Remove caches (never touches data/raw)
	rm -rf .pytest_cache .ruff_cache build *.egg-info src/*.egg-info
	find . -path ./$(VENV) -prune -o -type d -name __pycache__ -exec rm -rf {} +
