"""iXBRL accounts converter invariants (docs/19 §3)."""

import json
from pathlib import Path

import pytest

from maison730.accounts import KIND, parse_facts, summarise, to_envelope

COTTONRAKE = Path("data/raw/cottonrake-SC452226-FY2025.ixbrl.html")
OUIKNOB = Path("data/raw/ouiknob-SC723759-FY2025.ixbrl.html")


def test_cottonrake_summary():
    s = summarise(COTTONRAKE.read_text())
    assert s["tangible_assets"] == 55_691
    assert s["debtors"] == 267_452
    assert s["creditors"] == 199_116
    assert s["net_assets"] == 114_502
    assert s["cash"] == 7_425
    # Known limit: figures the filer left as plain table text (e.g.
    # Cottonrake's stocks) are invisible to an iXBRL parser by design.


def test_ouiknob_summary():
    s = summarise(OUIKNOB.read_text())
    assert s["tangible_assets"] == 18_860
    assert s["stocks"] == 1_500
    assert s["avg_employees"] == 1


def test_facts_are_deduplicated():
    facts = parse_facts(COTTONRAKE.read_text())
    keys = [(f.concept, f.context) for f in facts]
    assert len(keys) == len(set(keys))
    assert len(facts) > 20  # a real filing carries dozens of tagged facts


def test_envelope_shape():
    env = to_envelope(COTTONRAKE)
    assert env["fmt"] == "estate.data" and env["kind"] == KIND
    assert env["data"]["source"] == COTTONRAKE.name
    json.dumps(env)  # serialisable
