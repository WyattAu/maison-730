# One gate: lint + tests in a fixed order. `make check` is the only command
# a contributor needs; CI runs exactly this.
.PHONY: check check-full lint types test test-fast test-cov fix numbers golden wheel render

check: lint types test

check-full: check test-cov numbers

lint:
	@python3 tools/voice-lint.py --strict README.md docs/

types:
	@.venv/bin/mypy maison730/
	@.venv/bin/mypy tests/

test:
	@.venv/bin/python -m pytest -q

test-fast:
	@.venv/bin/python -m pytest -q -m "not slow"

test-cov:
	@.venv/bin/python -m pytest -q --cov=maison730 --cov-fail-under=90

fix:
	@.venv/bin/ruff check --fix --select I maison730 tests tools
	@.venv/bin/ruff format maison730 tests tools

numbers:
	@.venv/bin/python -m maison730.number_lint

golden:
	@REGEN=1 .venv/bin/python -m pytest -q tests/test_invariants.py &>/dev/null; echo "golden regenerated: tests/golden/cli.txt"

wheel:
	@.venv/bin/pip wheel . -w dist --no-deps -q && ls dist/maison730-*.whl

render:
	@.venv/bin/python -m maison730 --markdown > /tmp/maison730-render.md && echo "rendered to /tmp/maison730-render.md"
