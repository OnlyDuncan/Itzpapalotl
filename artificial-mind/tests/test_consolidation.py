from mind.organism import Organism
from mind.experience import Experience


def create_organism():

    organism = Organism()

    organism.experience(
        Experience(
            visual=["rain"],
            auditory=["rainfall"],
            colors=["blue"],
            novelty=0.8
        )
    )

    return organism


def test_memory_decay():

    organism = create_organism()

    memory = organism.memory.memories[0]

    before = memory.strength

    organism.memory.decay(10)

    assert memory.strength < before


def test_reinforcement():

    organism = create_organism()

    memory = organism.memory.memories[0]

    memory.strength = 0.5

    organism.memory.reinforce(memory)

    assert memory.strength > 0.5


def test_replay_reinforces_memory():

    organism = create_organism()

    memory = organism.memory.memories[0]

    memory.strength = 0.5

    organism.consolidation.deep_sleep_replay()

    assert memory.strength > 0.5
    assert memory.recall_count > 0


def test_pruning():

    organism = create_organism()

    organism.memory.memories[0].strength = 0.01

    organism.memory.prune()

    assert len(
        organism.memory.retrieve_all()
    ) == 0


def test_dream_preserves_real_memory_count():

    organism = create_organism()

    before = len(
        organism.memory.retrieve_all()
    )

    dream = organism.dream_engine.generate()

    organism.consolidation.consolidate_dream(
        dream
    )

    assert len(
        organism.memory.retrieve_all()
    ) == before