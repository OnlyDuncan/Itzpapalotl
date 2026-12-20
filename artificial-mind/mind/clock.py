from dataclasses import dataclass
import math


@dataclass
class BiologicalClock:

    elapsed_hours: float = 7.0

    @property
    def hour(self) -> float:
        return self.elapsed_hours % 24

    @property
    def day(self) -> int:
        return int(self.elapsed_hours // 24)

    def advance(self, hours: float):

        if hours < 0:
            raise ValueError(
                "Time cannot move backwards"
            )

        self.elapsed_hours += hours


    def circadian_drive(self) -> float:

        phase = (
            (self.hour - 4)
            * 2 * math.pi / 24
        )

        return (1 + math.cos(phase)) / 2