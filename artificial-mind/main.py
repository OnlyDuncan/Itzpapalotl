import json
from mind.organism import Organism
from mind.experience import Experience
from dataclasses import asdict
from pathlib import Path


organism = Organism()

experiences = [
    Experience(
        visual=["window", "rain"],
        auditory=["rainfall"],
        colors=["blue", "gray"],
        novelty=0.4
    ),

    Experience(
        visual=["window", "human"],
        auditory=["piano"],
        colors=["blue"],
        novelty=0.6
    ),

    Experience(
        visual=["bird", "tree"],
        auditory=["chirping"],
        colors=["green"],
        novelty=0.8
    ),

    Experience(
        visual=["ocean", "cloud"],
        auditory=["waves"],
        colors=["blue", "white"],
        novelty=0.9
    ),

    Experience(
        visual=["apple", "table"],
        auditory=[],
        colors=["red", "brown"],
        novelty=0.3
    )
]

# Simulate repeated experiences
for _ in range(5):
    for experience in experiences:
        organism.experience(experience)

organism.sleep()

dream = organism.dream(
    length=15,
    temperature=1.2,
    mutation_rate=0.3
)

if dream:

    for frame in dream.frames:

        print(f"\n--- Frame {frame.index} ---")

        for concept, activation in (
            frame.concepts.items()
        ):
            print(
                f"{concept}: {activation:.3f}"
            )

        print(
            f"Coherence: {frame.coherence:.3f}"
        )

        print(
            f"Arousal: {frame.arousal:.3f}"
        )

        print("Mutations:", frame.mutations)

organism.wake()


if dream:

    Path("data/dreams").mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        f"data/dreams/{dream.id}.json",
        "w"
    ) as file:

        json.dump(
            asdict(dream),
            file,
            indent=2,
            default=str
        )