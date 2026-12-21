"""Label-impact invariants (docs/03)."""

from maison730.labels import LABELS, claim_set, rank


def test_every_label_is_marked_and_verdicted():
    for l in LABELS:
        assert l.evidence
        assert l.verdict
        assert 0 <= l.reach <= 1 and 0 <= l.credibility <= 1
        assert 0 <= l.cost <= 1
        assert -0.5 <= l.legal_risk <= 1  # negative = risk REDUCTION (e.g. the mandatory matrix)


def test_provenance_and_halal_outrank_kosher_and_nutfree():
    order = [l.label for l in rank()]
    pos = {k: i for i, k in enumerate(order)}
    kosher = next(k for k in order if k.startswith("Kosher"))
    nutfree = next(k for k in order if k.startswith("Nut-free"))
    halal = next(k for k in order if k.startswith("Halal"))
    local = next(k for k in order if k.startswith("Local"))
    assert pos[local] < pos[kosher] and pos[halal] < pos[kosher]
    assert pos[halal] < pos[nutfree]


def test_claim_set_is_the_affirmative_verdicts():
    claims = claim_set()
    joined = " ".join(claims)
    assert "Halal-friendly" in joined
    assert "Local" in joined
    assert "14-allergen" in joined
    assert not any(c.startswith("Kosher") for c in claims)
    assert not any(c.startswith("Nut-free") for c in claims)


def test_the_fourteen_allergen_rule_is_present():
    # a 13-allergen framing would itself be a compliance error
    assert any("14-allergen" in l.label for l in LABELS)


def test_weights_are_documented_assumptions():
    # EV is a weighted composite; sanity: the mandatory matrix scores positive
    matrix = next(l for l in LABELS if "14-allergen" in l.label)
    assert matrix.ev() > 0
