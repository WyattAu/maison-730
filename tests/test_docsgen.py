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
        assert "£" in body, name


def test_readme_headline_is_a_subset_with_the_plan():
    from maison730.scenarios import SCENARIOS

    labels = [label for _, label in docsgen.HEADLINE]
    assert any("PLAN OF RECORD" in l for l in labels)
    assert 0 < len(labels) < len(SCENARIOS)
