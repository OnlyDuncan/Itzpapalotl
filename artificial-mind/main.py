from mind.organism import Organism
from mind.experience import Experience


organism = Organism()

for _ in range(10):
    organism.experience(
        Experience(
            visual=["window", "rain"], 
            auditory=["rainfall"],
            colors=["blue", "gray"],
            sound_intensity=0.2,
            novelty=0.3
        )
    )

organism.experience(
    Experience(
        visual=["window", "human"],
        auditory=["piano"],
        colors=["blue"],
        sound_intensity=0.4,
        novelty=0.6
    )
)

neighbors = organism.associations.get_neighbors(
    "visual:window"
)

sorted_neighbors = sorted(
    neighbors.items(),
    key=lambda item: item[1],
    reverse=True
)

for concept, strength in sorted_neighbors:
    print(f"{concept}: {strength:.3f}")

activations = organism.associations.spread_activation(
    seed="visual:rain",
    iterations=3,
    damping=0.8
)

for concept, activation in sorted(
    activations.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(f"{concept}: {activation:.3f}")



# experiences = [
#     Experience(
#         visual=["window", "rain"],
#         auditory=["rainfall"],
#         colors=["blue", "gray"],
#         sound_intensity=0.2,
#         novelty=0.4
#     ),
#     Experience(
#         visual=["bird", "tree"],
#         auditory=["chirping"],
#         colors=["green", "brown"],
#         sound_intensity=0.4,
#         novelty=0.8
#     ),
#     Experience(
#         visual=["human", "door"],
#         auditory=["slamming"],
#         colors=["white", "red"],
#         sound_intensity=0.9,
#         novelty=0.9
#     )
# ]

# for experience in experiences:
#     organism.experience(experience)

# organism.sleep()

# for memory in organism.memory.retrieve_all():
#     print("Visual:", memory.experience.visual)
#     print("Salience:", memory.salience)
#     print("State:", memory.internal_state)
#     print()

# print("Organism is sleeping:", organism.is_sleeping)