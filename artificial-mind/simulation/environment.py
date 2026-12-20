import random

from mind.experience import Experience


class Environment:

    def __init__(
        self,
        seed: int | None = None
    ):

        self.rng = random.Random(seed)

        self.scenes = [

            {
                "visual": ["window", "rain"],
                "auditory": ["rainfall"],
                "colors": ["blue", "gray"],
                "sound_intensity": 0.2
            },

            {
                "visual": ["bird", "tree"],
                "auditory": ["chirping"],
                "colors": ["green", "brown"],
                "sound_intensity": 0.3
            },

            {
                "visual": ["human", "door"],
                "auditory": ["slamming"],
                "colors": ["red", "white"],
                "sound_intensity": 0.9
            },

            {
                "visual": ["window", "human"],
                "auditory": ["piano"],
                "colors": ["blue", "white"],
                "sound_intensity": 0.4
            },

            {
                "visual": ["ocean", "cloud"],
                "auditory": ["waves"],
                "colors": ["blue", "white"],
                "sound_intensity": 0.3
            }
        ]

    def sample(self) -> Experience:

        scene = self.rng.choice(
            self.scenes
        )

        return Experience(
            visual=scene["visual"].copy(),
            auditory=scene["auditory"].copy(),
            colors=scene["colors"].copy(),
            sound_intensity=scene[
                "sound_intensity"
            ],
            novelty=self.rng.uniform(
                0.1, 0.9
            )
        )