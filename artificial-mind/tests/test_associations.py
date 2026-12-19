import pytest

from mind.associations import AssociationSystem


def test_association_strengthens():
    system = AssociationSystem()

    system.strengthen("rain", "window")
    first = system.get_strength("rain", "window")

    system.strengthen("rain", "window")
    second = system.get_strength("rain", "window")

    assert second > first


def test_association_is_symmetric():
    system = AssociationSystem()

    system.strengthen("rain", "window")

    assert system.get_strength(
        "rain", "window"
    ) == system.get_strength(
        "window", "rain"
    )


def test_association_is_bounded():
    system = AssociationSystem()

    for _ in range(1000):
        system.strengthen("rain", "window")

    assert 0 <= system.get_strength(
        "rain", "window"
    ) <= 1


def test_decay_weakens_association():
    system = AssociationSystem()

    system.strengthen("rain", "window")

    before = system.get_strength("rain", "window")

    system.decay()

    after = system.get_strength("rain", "window")

    assert after < before


def test_indirect_activation():
    system = AssociationSystem()

    system.strengthen("rain", "window", 0.9)
    system.strengthen("window", "piano", 0.8)

    activations = system.spread_activation(
        "rain",
        iterations=2
    )

    assert activations["piano"] == pytest.approx(
        0.9 * 0.8 * 0.8 * 0.8
    )