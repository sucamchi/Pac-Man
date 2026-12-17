install:
	@uv sync

run:
	@uv run python pac-man.py config.json

debug:
	@uv run python -m pdb pac-man.py config.json

clean:
	@find . -name __pycache__ -not -path "./.venv/*" -prune -exec rm -rf {} +
	@rm -rf .mypy_cache .pytest_cache
	@rm -rf tests/.mypy_cache
	@rm -rf src/.mypy_cache

lint:
	@uv run flake8 .
	@uv run mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

.PHONY: install run debug clean lint