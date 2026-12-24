# One gate: lint + types + tests in a fixed order. `make check` is the only
# command a contributor needs; CI runs exactly this. `make` alone prints help.
.DEFAULT_GOAL := help
.PHONY: help doctor check check-full lint types test test-shard deps test-fast test-cov fix deadcode numbers trailers golden wheel render changelog prereg

doctor:  ## Check the local toolchain, environment and forge reachability
	@python3 tools/doctor.py

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-12s %s\n", $$1, $$2}'

check: lint types test  ## The gate: voice-lint, mypy (code+tests), full test suite

check-full: check test-cov numbers  ## check + coverage floor + number-lint report

lint:  ## Strict voice-lint over README and docs/
	@python3 tools/voice-lint.py --strict README.md docs/

types:  ## mypy on the package and the tests
	@.venv/bin/mypy maison730/
	@.venv/bin/mypy tests/

test:  ## Full pytest suite (slowest tests printed)
	@.venv/bin/python -m pytest -q --durations=5 $(PYTEST_OPTS)

test-shard:  ## Parallel run, one file per worker (CI)
	@.venv/bin/python -m pytest -q -n auto --dist loadfile

deps:  ## Installed vs latest dev dependencies (run monthly)
	@uv pip list --outdated 2>/dev/null || .venv/bin/pip list --outdated

test-changed:  ## Only tests covering changed modules (testmon)
	@.venv/bin/python -m pytest -q --testmon $(PYTEST_OPTS)

test-fast:  ## Skip the slow tests (goldens, budgets)
	@.venv/bin/python -m pytest -q -m "not slow" $(PYTEST_OPTS)

test-cov:  ## Suite with the 90% coverage floor
	@.venv/bin/python -m pytest -q --cov=maison730 --cov-fail-under=90 $(PYTEST_OPTS)

fix:  ## Auto-fix imports and format (ruff)
	@.venv/bin/ruff check --fix --select I maison730 tests tools
	@.venv/bin/ruff format maison730 tests tools

trailers:  ## Check that every DONE backlog row is referenced by a commit
	@.venv/bin/python -m maison730.status --check-trailers

deadcode:  ## Vulture at 80% confidence (data constants are documented, not dead)
	@.venv/bin/vulture maison730/ --min-confidence 80

licences:  ## Regenerate docs/dev-licences.md from installed metadata
	@python3 tools/licences.py > docs/dev-licences.md && head -3 docs/dev-licences.md

numbers:  ## Number-lint: orphan figures per file against the ratchet
	@.venv/bin/python -m maison730.number_lint

golden:  ## Regenerate the golden snapshots (review the diff)
	@REGEN=1 .venv/bin/python -m pytest -q tests/test_invariants.py &>/dev/null; echo "golden regenerated: tests/golden/"

wheel:  ## Build the distribution wheel into dist/
	@uv build --wheel --out-dir dist -q 2>/dev/null || .venv/bin/pip wheel . -w dist --no-deps -q; ls dist/maison730-*.whl

render:  ## Render the markdown tables for pasting
	@.venv/bin/python -m maison730 --markdown > /tmp/maison730-render.md && echo "rendered to /tmp/maison730-render.md"

prereg:  ## Start a pre-registration: make prereg NAME=slug
	@test -n "$(NAME)" || { echo "usage: make prereg NAME=slug"; exit 2; }
	@f="docs/pre-registrations/$(shell date +%F)-$(NAME).md"; cp docs/pre-registrations/TEMPLATE.md "$$f"; echo "$$f"

changelog:  ## Regenerate CHANGELOG.md from conventional commits
	@.venv/bin/python tools/changelog.py > CHANGELOG.md && head -5 CHANGELOG.md
