# One gate: lint + tests in a fixed order. `make check` is the only command
# a contributor needs; CI runs exactly this.
.PHONY: check lint test render

check: lint test

lint:
	@python3 tools/voice-lint.py --strict README.md docs/

test:
	@.venv/bin/python -m pytest -q

render:
	@.venv/bin/python -m maison730 --markdown > /tmp/maison730-render.md && echo "rendered to /tmp/maison730-render.md"
