from dataclasses import asdict

from mind.internal_state import InternalState
from mind.memory import Memory, MemorySystem


class Organism: 

    def __init__(self):
        self.state = InternalState()
        self.memory = MemorySystem()
        self.is_sleeping = False

    def experience(self, stimulus):
        self.state.process_stimulus(stimulus)

        salience = (
            0.5 * stimulus.novelty
            + 0.3 * self.state.arousal
            + 0.2 * self.state.stress
        )

        memory = Memory(
            experience=stimulus,
            internal_state=asdict(self.state),
            salience=salience
        )

        self.memory.store(memory)

    def sleep(self):
        self.is_sleeping = True

    def wake(self):
        self.is_sleeping = False