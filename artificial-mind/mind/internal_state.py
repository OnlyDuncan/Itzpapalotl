from dataclasses import dataclass
import math

@dataclass
class InternalState:
    energy: float = 1.0
    arousal: float = 0.2
    stress: float = 0.0
    curiosity: float = 0.5
    comfort: float = 0.5
    sleep_pressure: float = 0.2

    def clamp(self):
        for name, value in vars(self).items():
            setattr(
                self,
                name,
                max(0.0, min(1.0, value))
            )

    def process_stimulus(self, experience):
        self.curiosity += experience.novelty * 0.1

        self.arousal += (
            experience.sound_intensity * 0.15
        )

        if experience.sound_intensity > 0.7:
            self.stress += 0.15

        if experience.sound_intensity < 0.3:
            self.comfort += 0.05

        self.clamp()


    def relax(
        self,
        value: float,
        baseline: float,
        rate: float,
        hours: float
    ) -> float:


        return (
            baseline
            + (value - baseline)
            * math.exp(-rate * hours)
        )


    def update_awake(self, hours: float):

        self.sleep_pressure = self.relax(
            self.sleep_pressure,
            1.0,
            0.12,
            hours
        )

        self.energy = self.relax(
            self.energy,
            0.0,
            0.06,
            hours
        )

        self.stress = self.relax(
            self.stress,
            0.1,
            0.4,
            hours
        )

        self.arousal = self.relax(
            self.arousal,
            0.2,
            0.5,
            hours
        )

        self.comfort = self.relax(
            self.comfort,
            0.5,
            0.3,
            hours
        )

        self.clamp()


    def update_asleep(self, hours: float):

        self.sleep_pressure = self.relax(
            self.sleep_pressure,
            0.0,
            0.35,
            hours
        )

        self.energy = self.relax(
            self.energy,
            1.0,
            0.4,
            hours
        )

        self.stress = self.relax(
            self.stress,
            0.05,
            0.5,
            hours
        )

        self.arousal = self.relax(
            self.arousal,
            0.05,
            0.8,
            hours
        )

        self.curiosity = self.relax(
            self.curiosity,
            0.5,
            0.2,
            hours
        )

        self.comfort = self.relax(
            self.comfort,
            0.7,
            0.3,
            hours
        )

        self.clamp()