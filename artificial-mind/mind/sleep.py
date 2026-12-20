from enum import Enum, auto

from mind.clock import BiologicalClock
from mind.internal_state import InternalState


class SleepStage(Enum):

    AWAKE = auto()
    LIGHT_SLEEP = auto()
    DEEP_SLEEP = auto()
    REM = auto()
    AWAKENING = auto()


class SleepController:

    def __init__(self):

        self.stage = SleepStage.AWAKE

        self.time_in_stage = 0.0
        self.total_sleep_time = 0.0
        self.completed_cycles = 0

        self.durations = {
            SleepStage.LIGHT_SLEEP: 0.25,
            SleepStage.DEEP_SLEEP: 0.75,
            SleepStage.REM: 0.5,
            SleepStage.AWAKENING: 0.25
        }

    def should_sleep(
        self,
        state: InternalState,
        clock: BiologicalClock
    ) -> bool:

        sleep_drive = (
            0.75 * state.sleep_pressure
            + 0.25 * clock.circadian_drive()
        )

        return (
            sleep_drive >= 0.75
            or state.energy <= 0.2
        )

    def transition(self, stage: SleepStage):

        self.stage = stage
        self.time_in_stage = 0.0

        if stage == SleepStage.AWAKE:

            self.total_sleep_time = 0.0
            self.completed_cycles = 0

    def should_wake(
        self,
        state: InternalState
    ) -> bool:

        sufficiently_recovered = (
            state.sleep_pressure <= 0.15
            and state.energy >= 0.85
        )

        return (
            self.completed_cycles >= 3
            and sufficiently_recovered
        ) or self.completed_cycles >= 5

    def update(
        self,
        hours: float,
        state: InternalState,
        clock: BiologicalClock
    ) -> SleepStage:

        self.time_in_stage += hours

        if self.stage == SleepStage.AWAKE:

            if self.should_sleep(state, clock):
                self.transition(
                    SleepStage.LIGHT_SLEEP
                )

            return self.stage

        self.total_sleep_time += hours

        duration = self.durations[self.stage]

        if self.time_in_stage < duration:
            return self.stage

        if self.stage == SleepStage.LIGHT_SLEEP:

            self.transition(
                SleepStage.DEEP_SLEEP
            )

        elif self.stage == SleepStage.DEEP_SLEEP:

            self.transition(
                SleepStage.REM
            )

        elif self.stage == SleepStage.REM:

            self.completed_cycles += 1

            if self.should_wake(state):

                self.transition(
                    SleepStage.AWAKENING
                )

            else:

                self.transition(
                    SleepStage.LIGHT_SLEEP
                )

        elif self.stage == SleepStage.AWAKENING:

            self.transition(
                SleepStage.AWAKE
            )

        return self.stage