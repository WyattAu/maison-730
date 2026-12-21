"""Supplier EV scoring invariants (docs/22)."""

import pytest

from maison730.suppliers import Quote, Weights, ev_score, rank


def q(name, cost=10.0, qual=3.0, rel=0.9, mo=100.0, lead=5, ev="A"):
    return Quote(name, "test", cost, qual, rel, mo, lead, evidence=ev)


def test_cheaper_wins_at_equal_quality():
    ranked = rank([q("expensive", cost=12), q("cheap", cost=10)])
    assert ranked[0][0].supplier == "cheap"


def test_higher_quality_wins_at_equal_price():
    ranked = rank([q("basic", qual=2), q("premium", qual=5)])
    assert ranked[0][0].supplier == "premium"


def test_unreliable_loses():
    ranked = rank([q("flaky", rel=0.5), q("solid", rel=0.99)])
    assert ranked[0][0].supplier == "solid"


def test_large_moq_is_penalised():
    ranked = rank([q("bulk", mo=2000), q("small", mo=100)])
    assert ranked[0][0].supplier == "small"


def test_validation_rejects_unclassified_evidence():
    with pytest.raises(ValueError):
        ev_score(q("x", ev="?"))
    with pytest.raises(ValueError):
        ev_score(q("x", qual=7))


def test_weights_sum_to_one():
    assert Weights().total() == pytest.approx(1.0)


def test_rank_empty_and_deterministic():
    assert rank([]) == []
    a = rank([q("b"), q("a")])
    b = rank([q("a"), q("b")])
    assert [x[0].supplier for x in a] == [x[0].supplier for x in b]
