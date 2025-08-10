.PHONY: help create-env lint format test run clean
help:
	@echo "make create-env | lint | format | test | run | clean"
create-env:
	mamba env create -f environment.yml || mamba env update -f environment.yml
	@echo "🚀 Activar con: mamba activate ds101"
lint:
	ruff check src tests
	isort --check-only src tests
	black --check src tests
format:
	ruff check --fix src tests
	isort src tests
	black src tests
test:
	pytest -q --cov=src --cov-report=term-missing
run:
	python -m ds101.cli
clean:
	rm -rf .pytest_cache .ruff_cache .mypy_cache build dist *.egg-info
