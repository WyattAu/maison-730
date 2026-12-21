# One gate: lint + tests in a fixed order. `make check` is the only command
# a contributor needs; CI runs exactly this.
.PHONY: check lint types test fix render

check: lint types test

lint:
	@python3 tools/voice-lint.py --strict README.md docs/

types:
	@.venv/bin/mypy maison730/

test:
	@.venv/bin/python -m pytest -q --cov=maison730 --cov-fail-under=90

fix:
	@.venv/bin/ruff check --fix --select I maison730 tests tools
	@.venv/bin/ruff format maison730 tests tools

render:
	@.venv/bin/python -m maison730 --markdown > /tmp/maison730-render.md && echo "rendered to /tmp/maison730-render.md"
