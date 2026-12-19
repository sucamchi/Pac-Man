MYPY_FLAGS = --warn-return-any --warn-unused-ignores \
			 --ignore-missing-imports --disallow-untyped-defs \
			 --check-untyped-defs

install:
	@uv sync

run:
	@uv run python pac-man.py config.json

help:
	@echo "Available commands:"
	@echo "  make install  - Install dependencies"
	@echo "  make run      - Run the application"
	@echo "  make help     - Print help sheet"
	@echo "  make debug    - Run in debug mode"
	@echo "  make clean    - Remove temporary files"
	@echo "  make lint     - Run flake8 and mypy"

debug:
	@uv run python -m pdb pac-man.py config.json

clean:
	@find . -type d \( \
		-name "__pycache__" -o \
		-name "*.egg-info" -o \
		-name ".mypy_cache" -o \
		-name ".pytest_cache" \
	\) -prune -exec rm -rf {} +
	@rm -rf build dist

lint:
	@uv run flake8 .
	@uv run mypy . $(MYPY_FLAGS)

.DEFAULT_GOAL := help
.PHONY: install run help debug clean lint