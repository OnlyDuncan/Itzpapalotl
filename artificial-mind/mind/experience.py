from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

@dataclass
class Experience:
    visual: list[str]
    auditory: list[str]
    colors: list[str]

    temperature: float = 22.0
    sound_intensity: float = 0.0
    novelty: float = 0.0

    id: str = field(
        default_factory=lambda: str(uuid4())
    )

    timestamp: datetime = field(
        default_factory=datetime.now
    )

# experience = Experience(
#     visual=["window", "rain"],
#     auditory=["rainfall"],
#     colors=["blue", "gray"],
#     temperature=18.0,
#     sound_intensity=0.3,
#     novelty=0.6
# )