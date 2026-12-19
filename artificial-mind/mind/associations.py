from itertools import combinations
import math


class AssociationSystem:

    def __init__(self):
        self.graph: dict[str, dict[str, float]] = {}

    def add_concept(self, concept: str):
        if concept not in self.graph:
            self.graph[concept] = {}

    def get_strength(self, a: str, b: str) -> float:
        return self.graph.get(a, {}).get(b, 0.0)

    def get_neighbors(self, concept: str):
        return self.graph.get(concept, {}).copy()

    def strengthen(
            self,
            a: str,
            b: str,
            learning_rate: float = 0.15
    ):
        if a == b:
            return

        self.add_concept(a)
        self.add_concept(b)

        current_weight = self.get_strength(a, b)

        new_weight = (
            current_weight
            + learning_rate * (1 - current_weight)
        )

        self.graph[a][b] = new_weight
        self.graph[b][a] = new_weight

    def learn(self, concepts: list[str], learning_rate=0.15):

        concepts = list(dict.fromkeys(concepts))

        for concept in concepts:
            self.add_concept(concept)

        for a, b in combinations(concepts, 2):
            self.strengthen(a, b, learning_rate)

    def decay(self, elapsed_time=1.0, decay_rate=0.05):

        factor = math.exp(-decay_rate * elapsed_time)

        for a in self.graph:
            for b in self.graph[a]:
                self.graph[a][b] *= factor

    def prune(self, threshold=0.05):

        for a in self.graph:

            weak_connections = [
                b for b, weight in self.graph[a].items()
                if weight < threshold
            ]

            for b in weak_connections:
                del self.graph[a][b]

    def spread_activation(
            self,
            seed: str,
            iterations: int = 3,
            damping: float = 0.8,
            threshold: float = 0.01
    ):

        if seed not in self.graph:
            return {}

        activations = {seed: 1.0}
        frontier = {seed: 1.0}

        for _ in range(iterations):

            next_frontier = {}

            for concept, activation in frontier.items():

                neighbors = self.get_neighbors(concept)

                for neighbor, weight in neighbors.items():

                    propagated = (
                        activation * weight * damping
                    )

                    if propagated < threshold:
                        continue

                    previous = activations.get(
                        neighbor, 0.0
                    )

                    if propagated > previous:

                        activations[neighbor] = propagated

                        next_frontier[neighbor] = propagated

            frontier = next_frontier

            if not frontier:
                break

        return activations