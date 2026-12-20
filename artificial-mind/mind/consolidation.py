import random

from mind.memory import MemorySystem
from mind.associations import AssociationSystem
from mind.dreaming import Dream


class ConsolidationEngine:

    def __init__(
        self,
        memory: MemorySystem,
        associations: AssociationSystem,
        seed: int | None = None
    ):

        self.memory = memory
        self.associations = associations
        self.rng = random.Random(seed)


    def deep_sleep_replay(
        self,
        count: int = 5
    ) -> list[str]:

        memories = self.memory.retrieve_all()

        if not memories:
            return []

        weights = [
            (memory.salience + 0.05)
            * memory.strength
            for memory in memories
        ]

        if sum(weights) == 0:
            weights = [1.0] * len(memories)

        selected = self.rng.choices(
            memories,
            weights=weights,
            k=count
        )

        replayed_ids = []

        for memory in selected:

            self.memory.reinforce(
                memory,
                amount=0.1
            )

            self.associations.learn(
                memory.experience.get_concepts(),
                learning_rate=0.03
            )

            replayed_ids.append(
                memory.experience.id
            )

        return replayed_ids


    def consolidate_dream(
        self,
        dream: Dream
    ) -> int:

        if not dream.frames:
            return 0

        activation_totals = {}

        for frame in dream.frames:

            for concept, activation in (
                frame.concepts.items()
            ):
                activation_totals[concept] = (
                    activation_totals.get(
                        concept, 0.0
                    ) + activation
                )

        average_activations = {
            concept: total / len(dream.frames)
            for concept, total
            in activation_totals.items()
        }

        reinforced = 0

        for memory in self.memory.retrieve_all():

            concepts = (
                memory.experience.get_concepts()
            )

            if not concepts:
                continue

            relevance = sum(
                average_activations.get(
                    concept, 0.0
                )
                for concept in concepts
            ) / len(concepts)

            if relevance >= 0.15:

                self.memory.reinforce(
                    memory,
                    amount=0.2 * relevance
                )

                reinforced += 1

        return reinforced
