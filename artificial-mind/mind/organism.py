from dataclasses import asdict

from mind.internal_state import InternalState
from mind.memory import Memory, MemorySystem
from mind.associations import AssociationSystem
from mind.dreaming import DreamEngine, Dream
from mind.clock import BiologicalClock

from mind.sleep import (
    SleepController,
    SleepStage
)

from mind.consolidation import (
    ConsolidationEngine
)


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

        self.clock = BiologicalClock()

        self.sleep_controller = SleepController()

        self.consolidation = ConsolidationEngine(
            self.memory,
            self.associations
        )

        self.active_dream = None

        self.events = []


    @property
    def is_sleeping(self) -> bool:

        return (
            self.sleep_controller.stage
            != SleepStage.AWAKE
        )


    def experience(self, stimulus):

        if self.is_sleeping:
            return
        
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


    def begin_dream(self):

        memory = (
            self.dream_engine.select_seed_memory()
        )

        if memory is None:
            return

        self.active_dream = Dream()

        initial = (
            self.dream_engine.create_initial_frame(
                memory
            )
        )

        self.active_dream.frames.append(initial)


    def advance_dream(self):

        if self.active_dream is None:
            return

        previous = self.active_dream.frames[-1]

        if not previous.concepts:
            return

        if len(self.active_dream.frames) >= 120:
            return

        temperature = (
            0.8 + self.state.stress * 1.5
        )

        mutation_rate = (
            0.1 + self.state.stress * 0.4
        )

        frame = self.dream_engine.next_frame(
            previous,
            temperature=temperature,
            mutation_rate=mutation_rate
        )

        self.active_dream.frames.append(frame)


    def finish_dream(self):

        if self.active_dream is None:
            return

        self.consolidation.consolidate_dream(
            self.active_dream
        )

        self.dreams.append(
            self.active_dream
        )

        self.active_dream = None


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

        if not self.is_sleeping:

            self.sleep_controller.transition(
                SleepStage.LIGHT_SLEEP
            )


    def wake(self):

        if self.active_dream is not None:
            self.finish_dream()

        self.sleep_controller.transition(
            SleepStage.AWAKE
        )


    def tick(
        self,
        hours: float = 0.25,
        stimulus=None
    ):

        if hours != 0.25:
            raise ValueError(
                "Current simulation requires "
                "15-minute ticks"
            )

        previous_stage = (
            self.sleep_controller.stage
        )

        self.clock.advance(hours)

        # Update internal physiology
        if previous_stage == SleepStage.AWAKE:

            self.state.update_awake(hours)

            if stimulus is not None:
                self.experience(stimulus)

        else:

            self.state.update_asleep(hours)


        # Long-term forgetting
        self.memory.decay(hours)

        self.associations.decay(
            elapsed_time=hours,
            decay_rate=0.002
        )

        # Activity during REM
        if previous_stage == SleepStage.REM:

            for _ in range(10):
                self.advance_dream()

        # Update sleep state
        current_stage = (
            self.sleep_controller.update(
                hours,
                self.state,
                self.clock
            )
        )

        # Handle state transitions
        if current_stage != previous_stage:

            self.on_stage_transition(
                previous_stage,
                current_stage
            )

        return current_stage


    def on_stage_transition(
        self,
        previous: SleepStage,
        current: SleepStage
    ):

        event = {
            "day": self.clock.day,
            "hour": self.clock.hour,
            "from": previous.name,
            "to": current.name
        }

        self.events.append(event)

        if previous == SleepStage.REM:

            self.finish_dream()

        if current == SleepStage.DEEP_SLEEP:

            self.consolidation.deep_sleep_replay()

        elif current == SleepStage.REM:

            self.begin_dream()

        elif current == SleepStage.AWAKENING:

            self.memory.prune()

            self.associations.prune()