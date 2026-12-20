from dataclasses import dataclass
from mind.experience import Experience
import math

@dataclass
class Memory:
    experience: Experience
    internal_state: dict[str, float]
    salience: float
    strength: float = 1.0
    recall_count: int = 0

class MemorySystem:

    def __init__(self):
        self.memories: list[Memory] = []

    def store(self, memory: Memory):
        self.memories.append(memory)

    def retrieve_all(self):
        return self.memories

    def retrieve_significant(self, threshold=0.5):
        return [
            memory
            for memory in self.memories
            if memory.salience >= threshold
        ]

    def decay(
        self,
        hours: float,
        decay_rate: float = 0.02
    ):

        for memory in self.memories:

            protection = (
                1 - 0.8 * memory.salience
            )

            effective_rate = (
                decay_rate * protection
            )

            memory.strength *= math.exp(
                -effective_rate * hours
            )


    def reinforce(
        self,
        memory: Memory,
        amount: float = 0.15
    ):
        
        memory.strength += (
            amount * (1 - memory.strength)
        )

        memory.strength = min(
            1.0,
            memory.strength
        )

        memory.recall_count += 1


    def prune(self, threshold: float = 0.05):

        before = len(self.memories)

        self.memories = [
            memory
            for memory in self.memories
            if memory.strength >= threshold
        ]

        return before - len(self.memories)