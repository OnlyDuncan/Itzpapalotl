from dataclasses import dataclass
from mind.experience import Experience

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