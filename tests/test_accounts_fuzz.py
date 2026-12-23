"""The iXBRL parser tolerates garbage (#337).

It reads third-party HTML, so the contract is: any input either parses to
facts or is handled without an unexpected exception. Truncated real
filings are the most likely real-world corruption (a partial download).
"""

from __future__ import annotations

import random
from pathlib import Path

import pytest

from maison730.accounts import parse_facts, summarise

RAW = sorted(Path("data/raw").glob("*.html"))


def test_real_filings_still_parse():
    assert RAW, "no committed filings to fuzz from"
    for p in RAW:
        assert parse_facts(p.read_text())


@pytest.mark.parametrize("cut", [0.01, 0.1, 0.5, 0.9])
def test_truncated_filings_never_raise(cut):
    for p in RAW:
        text = p.read_text()
        parse_facts(text[: int(len(text) * cut)])  # must not raise


def test_random_garbage_never_raises():
    rng = random.Random(337)
    alphabet = '<>="/ ix:nonFraction contextRef sign="£1,234.5 abc \n\t'
    for _ in range(200):
        junk = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 400)))
        parse_facts(junk)


def test_empty_and_whitespace():
    assert parse_facts("") == []
    assert parse_facts("   \n\t ") == []
    assert summarise("") == {}
