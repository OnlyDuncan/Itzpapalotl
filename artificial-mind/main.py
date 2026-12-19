from mind.organism import Organism
from mind.experience import Experience


organism = Organism()

experiences = [
    Experience(
        visual=["window", "rain"],
        auditory=["rainfall"],
        colors=["blue", "gray"],
        sound_intensity=0.2,
        novelty=0.4
    ),
    Experience(
        visual=["bird", "tree"],
        auditory=["chirping"],
        colors=["green", "brown"],
        sound_intensity=0.4,
        novelty=0.8
    ),
    Experience(
        visual=["human", "door"],
        auditory=["slamming"],
        colors=["white", "red"],
        sound_intensity=0.9,
        novelty=0.9
    )
]

for experience in experiences:
    organism.experience(experience)

organism.sleep()

for memory in organism.memory.retrieve_all():
    print("Visual:", memory.experience.visual)
    print("Salience:", memory.salience)
    print("State:", memory.internal_state)
    print()

print("Organism is sleeping:", organism.is_sleeping)