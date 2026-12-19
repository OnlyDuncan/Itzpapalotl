from dataclasses import dataclass

@dataclass
class InternalState:
    energy: float = 1.0
    arousal: float = 0.2
    stress: float = 0.0
    curiosity: float = 0.5
    comfort: float = 0.5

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

        self.energy -= 0.02

        self.clamp()