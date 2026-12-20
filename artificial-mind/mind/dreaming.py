from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4
import random

from mind.memory import MemorySystem, Memory
from mind.associations import AssociationSystem



@dataclass
class DreamFrame:
    index: int
    concepts: dict[str, float]
    source_memory_ids: list[str]

    arousal: float = 0.0
    coherence: float = 1.0

    mutations: list[str] = field(
        default_factory=list
    )


@dataclass
class Dream:
    frames: list[DreamFrame] = field(
        default_factory=list
    )

    id: str = field(
        default_factory=lambda: str(uuid4())
    )

    timestamp: datetime = field(
        default_factory=datetime.now
    )

    source: str="dream"



class DreamEngine:

    def __init__(
        self,
        memory: MemorySystem,
        associations: AssociationSystem,
        seed: int | None = None
    ):
        self.memory = memory
        self.associations = associations

        self.rng = random.Random(seed)


    def select_seed_memory(self) -> Memory | None:

        memories = self.memory.retrieve_all()

        if not memories:
            return None

        weights = [
            (memory.salience + 0.05)
            * memory.strength
            for memory in memories
        ]

        if sum(weights) == 0:
            return self.rng.choice(memories)

        return self.rng.choices(
            memories,
            weights=weights,
            k=1
        )[0]


    def create_initial_frame(
        self,
        memory: Memory
    ) -> DreamFrame:

        concepts = memory.experience.get_concepts()

        activations = {
            concept: 1.0
            for concept in concepts
        }

        return DreamFrame(
            index=0,
            concepts=activations,
            source_memory_ids=[
                memory.experience.id
            ],
            arousal=memory.internal_state.get(
                "arousal", 0.2
            ),
            coherence=1.0
        )


    def activate_associations(
        self,
        concepts: dict[str, float],
        iterations: int = 2
    ) -> dict[str, float]:

        combined = {}

        for concept, strength in concepts.items():

            activations = (
                self.associations.spread_activation(
                    seed=concept,
                    iterations=iterations
                )
            )

            for neighbor, activation in activations.items():

                weighted = activation * strength

                previous = combined.get(
                    neighbor, 0.0
                )

                combined[neighbor] = max(
                    previous,
                    weighted
                )

        return combined


    def decay_activations(
        self,
        concepts: dict[str, float],
        retention: float = 0.75,
        threshold: float = 0.1
    ) -> dict[str, float]:

        return {
            concept: activation * retention
            for concept, activation in concepts.items()
            if activation * retention >= threshold
        }


    def sample_concept(
        self,
        candidates: dict[str, float],
        temperature: float = 1.0
    ) -> str | None:

        if not candidates:
            return None

        temperature = max(0.1, temperature)

        concepts = list(candidates.keys())

        weights = [
            max(candidates[concept], 0.0)
            ** (1 / temperature)
            for concept in concepts
        ]

        if sum(weights) == 0:
            return self.rng.choice(concepts)

        return self.rng.choices(
            concepts,
            weights=weights,
            k=1
        )[0]


    def mutate(
        self,
        concepts: dict[str, float],
        mutation_rate: float = 0.2
    ) -> tuple[dict[str, float], list[str]]:

        result = concepts.copy()
        mutations = []

        if not result:
            return result, mutations

        if self.rng.random() >= mutation_rate:
            return result, mutations

        original = self.rng.choice(
            list(result.keys())
        )

        modality = original.split(":", 1)[0]

        alternatives = [
            concept
            for concept in self.associations.graph
            if concept.startswith(f"{modality}:")
            and concept not in result
        ]

        if not alternatives:
            return result, mutations

        replacement = self.rng.choice(alternatives)

        activation = result.pop(original)

        result[replacement] = activation

        mutations.append(
            f"replaced:{original}->{replacement}"
        )

        return result, mutations


    def calculate_coherence(
        self,
        previous: dict[str, float],
        current: dict[str, float]
    ) -> float:

        a = set(previous.keys())
        b = set(current.keys())

        union = a | b

        if not union:
            return 1.0

        return len(a & b) / len(union)


    def next_frame(
        self,
        previous: DreamFrame,
        temperature: float = 1.0,
        mutation_rate: float = 0.2,
        max_concepts: int = 8
    ) -> DreamFrame:

        candidates = self.activate_associations(
            previous.concepts
        )

        concepts = self.decay_activations(
            previous.concepts
        )

        mutations = []

        # Remove concepts that are already active
        candidates = {
            concept: activation
            for concept, activation in candidates.items()
            if concept not in concepts
        }

        # Introduce up to two associated concepts
        for _ in range(2):

            selected = self.sample_concept(
                candidates,
                temperature
            )

            if selected is None:
                break

            concepts[selected] = candidates.pop(
                selected
            )

            mutations.append(
                f"associated:{selected}"
            )

        # Introduce unexpected sensory changes
        concepts, changes = self.mutate(
            concepts,
            mutation_rate
        )

        mutations.extend(changes)

        # Limit active concepts
        concepts = dict(
            sorted(
                concepts.items(),
                key=lambda item: item[1],
                reverse=True
            )[:max_concepts]
        )

        coherence = self.calculate_coherence(
            previous.concepts,
            concepts
        )

        arousal = previous.arousal
        arousal = max(0.0, min(1.0, arousal))

        return DreamFrame(
            index=previous.index + 1,
            concepts=concepts,
            source_memory_ids=(
                previous.source_memory_ids.copy()
            ),
            arousal=arousal,
            coherence=coherence,
            mutations=mutations
        )


    def generate(
        self,
        length: int = 20,
        temperature: float = 1.0,
        mutation_rate: float = 0.2
    ) -> Dream | None:

        if length < 1:
            raise ValueError(
                "Dream length must be positive"
            )

        seed_memory = self.select_seed_memory()

        if seed_memory is None:
            return None

        dream = Dream()

        initial = self.create_initial_frame(
            seed_memory
        )

        dream.frames.append(initial)

        for _ in range(length - 1):

            previous = dream.frames[-1]

            if not previous.concepts:
                break

            frame = self.next_frame(
                previous,
                temperature=temperature,
                mutation_rate=mutation_rate
            )

            dream.frames.append(frame)

        return dream



# {
#   "index": 3,
#   "concepts": {
#     "visual:bird": 0.85,
#     "audio:piano": 0.64,
#     "color:red": 0.92
#   },
#   "source_memory_ids": ["memory-001"],
#   "arousal": 0.72,
#   "coherence": 0.45,
#   "mutations": [
#     "removed:visual:window",
#     "introduced:visual:bird"
#   ]
# }