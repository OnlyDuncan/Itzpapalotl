import pytest

from mind.organism import Organism
from mind.sleep import SleepStage
from mind.clock import BiologicalClock
from mind.internal_state import InternalState
from mind.experience import Experience


def test_clock_wraps():

    clock = BiologicalClock(
        elapsed_hours=23
    )

    clock.advance(2)

    assert clock.hour == 1
    assert clock.day == 1


def test_awake_pressure_increases():

    state = InternalState()

    before = state.sleep_pressure

    state.update_awake(2)

    assert state.sleep_pressure > before


def test_sleep_pressure_decreases():

    state = InternalState(
        sleep_pressure=0.9
    )

    state.update_asleep(2)

    assert state.sleep_pressure < 0.9


def test_sleep_restores_energy():

    state = InternalState(
        energy=0.2
    )

    state.update_asleep(2)

    assert state.energy > 0.2


def test_stress_returns_to_baseline():

    state = InternalState(
        stress=0.9
    )

    state.update_awake(5)

    assert 0.1 < state.stress < 0.9


def test_sleep_transition():

    organism = Organism()

    organism.state.energy = 0.1

    organism.tick()

    assert (
        organism.sleep_controller.stage
        == SleepStage.LIGHT_SLEEP
    )


def test_sleep_ignores_stimuli():

    organism = Organism()

    organism.sleep()

    organism.experience(
        Experience(
            visual=["bird"],
            auditory=[],
            colors=["blue"]
        )
    )

    assert len(
        organism.memory.retrieve_all()
    ) == 0


def test_invalid_tick():

    organism = Organism()

    with pytest.raises(ValueError):

        organism.tick(hours=-1)