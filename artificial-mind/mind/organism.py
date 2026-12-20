from dataclasses import asdict

from mind.internal_state import InternalState
from mind.memory import Memory, MemorySystem
from mind.associations import AssociationSystem
from mind.dreaming import DreamEngine, Dream


class Organism: 

    def __init__(self):
        self.state = InternalState()
        self.memory = MemorySystem()
        self.associations = AssociationSystem()

        self.dream_engine = DreamEngine(
            self.memory,
            self.associations
        )

        self.dreams: list[Dream] = []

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

        concepts = stimulus.get_concepts()

        learning_rate = 0.05 + 0.25 * salience

        self.associations.learn(
            concepts,
            learning_rate
        )


    def dream(
        self,
        length: int = 20,
        temperature: float = 1.0,
        mutation_rate: float = 0.2
    ):

        if not self.is_sleeping:
            raise RuntimeError(
                "Organism must be asleep to dream"
            )

        dream = self.dream_engine.generate(
            length=length,
            temperature=temperature,
            mutation_rate=mutation_rate
        )

        if dream is not None:
            self.dreams.append(dream)

        return dream
    

    def sleep(self):
        self.is_sleeping = True


    def wake(self):
        self.is_sleeping = False