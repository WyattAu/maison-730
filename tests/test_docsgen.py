"""Emitted docs tables cannot drift (E2)."""

from maison730 import docsgen


def test_every_marked_block_matches_the_model():
    assert docsgen.check() == []


def test_emit_is_idempotent():
    docsgen.emit()
    assert docsgen.check() == []


def test_blocks_are_nonempty_tables():
    for name, fn in docsgen.BLOCKS.items():
        body = fn()
        assert body.startswith("| "), name
        if name in ("scenarios", "headline"):
            assert "£" in body, name


def test_readme_headline_is_a_subset_with_the_plan():
    from maison730.scenarios import SCENARIOS

    labels = [label for _, label in docsgen.HEADLINE]
    assert any("PLAN OF RECORD" in l for l in labels)
    assert 0 < len(labels) < len(SCENARIOS)


def test_manifest_covers_every_doc_and_none_is_missing():
    from pathlib import Path

    body = docsgen.manifest_block()
    names = [p.name for p in Path("docs").glob("*.md") if p.name not in ("INDEX.md", "dev-licences.md", "12a-macphail-chase.md", "43a-edinburgh-popup.md", "43b-ready-to-send-emails.md")]
    for n in names:
        assert n in body, n
    assert "MISSING" not in body, "a doc has no Doc control line"


ALLOWED_STATUS = ("CURRENT", "DRAFT", "SENT", "SUPERSEDED")


def test_doc_control_grammar():
    """Allowed status vocabulary; a SUPERSEDED doc must name its successor."""
    from pathlib import Path

    for p in Path("docs").glob("*.md"):
        if p.name in ("INDEX.md", "dev-licences.md", "12a-macphail-chase.md", "43a-edinburgh-popup.md", "43b-ready-to-send-emails.md"):
            continue
        m = docsgen.DOC_CONTROL.search(p.read_text())
        assert m, f"{p}: no Doc control line"
        parts = [x.strip() for x in m.group("body").split(",")]
        import datetime as _dt

        stamp = _dt.date.fromisoformat(parts[1])
        assert stamp <= _dt.date.today(), f"{p}: doc-control date {stamp} is in the future"
        assert parts[0].startswith("v"), f"{p}: version stamp must start with v"
        status = parts[2]
        head = status.split(" ")[0].split("(")[0]
        assert head in ALLOWED_STATUS, f"{p}: status {status!r} not in {ALLOWED_STATUS}"
        if head == "SUPERSEDED":
            assert "docs/" in status, f"{p}: SUPERSEDED must name its successor"


def test_status_is_derived_not_typed():
    from pathlib import Path as _Path

    from maison730.status import backlog_counts, git_state

    counts = backlog_counts(_Path("docs/25-expansion-backlog-3.md"))
    assert sum(counts.values()) >= 40  # every numbered row has a counted status
    assert "dirty" in git_state()


def test_status_parses_refs_trailers():
    from maison730.status import parse_refs

    refs = parse_refs("abc123 #194, #186\ndef456 #194")
    assert refs["194"] == ["abc123", "def456"]
    assert refs["186"] == ["abc123"]


def test_emit_docs_time_budget():
    """#192: the docs pipeline runs on every commit - keep it fast."""
    import time

    t0 = time.process_time()
    docsgen.check()
    assert time.process_time() - t0 < 0.5


def test_trailer_gaps_lists_unreferenced_done_rows(tmp_path, monkeypatch):
    from maison730 import status

    doc = tmp_path / "b.md"
    doc.write_text("| 1 | x | DONE | P1 |\n| 2 | y | OPEN | P1 |\n")
    monkeypatch.setattr(status, "TRAILER_SCOPE", (doc,))
    monkeypatch.setattr(status, "backlog_refs", lambda: {"1": ["abc"]})
    assert status.trailer_gaps() == []
    monkeypatch.setattr(status, "backlog_refs", lambda: {})
    assert len(status.trailer_gaps()) == 1
