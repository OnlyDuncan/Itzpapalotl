import json
from pathlib import Path

from mind.organism import Organism
from simulation.environment import Environment


organism = Organism()

environment = Environment(seed=42)

days = 7
ticks_per_day = 96

history = []

for _ in range(days * ticks_per_day):

    stimulus = None

    if not organism.is_sleeping:

        stimulus = environment.sample()

    stage = organism.tick(
        hours=0.25,
        stimulus=stimulus
    )

    history.append({
        "elapsed_hours": (
            organism.clock.elapsed_hours
        ),
        "hour": organism.clock.hour,
        "day": organism.clock.day,
        "stage": stage.name,
        "energy": organism.state.energy,
        "stress": organism.state.stress,
        "sleep_pressure": (
            organism.state.sleep_pressure
        ),
        "memory_count": len(
            organism.memory.retrieve_all()
        ),
        "dream_count": len(
            organism.dreams
        )
    })


for event in organism.events:

    print(
        f"Day {event['day']} "
        f"{event['hour']:05.2f}: "
        f"{event['from']} -> "
        f"{event['to']}"
    )


print("\n--- Final statistics ---")

print(
    "Memories:",
    len(organism.memory.retrieve_all())
)

print(
    "Dreams:",
    len(organism.dreams)
)

print(
    "Concepts:",
    len(organism.associations.graph)
)

Path("data").mkdir(exist_ok=True)

with open(
    "data/simulation_history.json",
    "w"
) as file:

    json.dump(
        history,
        file,
        indent=2
    )