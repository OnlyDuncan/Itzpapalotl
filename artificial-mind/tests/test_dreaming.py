from mind.dreaming import DreamEngine, DreamFrame
from mind.organism import Organism
from mind.experience import Experience


def create_test_organism():

    organism = Organism()

    organism.experience(
        Experience(
            visual=["rain", "window"],
            auditory=["rainfall"],
            colors=["blue"],
            novelty=0.8
        )
    )

    organism.experience(
        Experience(
            visual=["window", "bird"],
            auditory=["chirping"],
            colors=["blue", "green"],
            novelty=0.7
        )
    )

    return organism


def test_empty_memory():

    organism = Organism()

    assert (
        organism.dream_engine.generate()
        is None
    )


def test_dream_length():

    organism = create_test_organism()

    dream = organism.dream_engine.generate(
        length=10
    )

    assert len(dream.frames) == 10


def test_activation_bounds():

    organism = create_test_organism()

    dream = organism.dream_engine.generate(
        length=10
    )

    for frame in dream.frames:
        for activation in frame.concepts.values():
            assert 0 <= activation <= 1


def test_reproducibility():

    organism = create_test_organism()

    engine_a = DreamEngine(
        organism.memory,
        organism.associations,
        seed=42
    )

    engine_b = DreamEngine(
        organism.memory,
        organism.associations,
        seed=42
    )

    dream_a = engine_a.generate()
    dream_b = engine_b.generate()

    assert dream_a.frames == dream_b.frames


def test_coherence():

    organism = create_test_organism()

    coherence = (
        organism.dream_engine.calculate_coherence(
            {"rain": 1, "blue": 1},
            {"rain": 1, "bird": 1}
        )
    )

    assert coherence == 1 / 3


def test_previous_frame_unchanged():

    organism = create_test_organism()

    frame = DreamFrame(
        index=0,
        concepts={"visual:rain": 1.0},
        source_memory_ids=[]
    )

    original = frame.concepts.copy()

    organism.dream_engine.next_frame(frame)

    assert frame.concepts == original


def test_dream_does_not_modify_memory():

    organism = create_test_organism()

    before = len(
        organism.memory.retrieve_all()
    )

    organism.dream_engine.generate()

    after = len(
        organism.memory.retrieve_all()
    )

    assert before == after