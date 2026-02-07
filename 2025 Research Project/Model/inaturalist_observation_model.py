"""
INaturalist Observation Model

MODEL DESCRIPTION
- N number of critters have a random walk with a given step length
- Observer moves 1 step length in a straight line and the critters move one step length on their random walk
- Observer has a perceptive radius
- Calculate the Euclidean distance between the observer and each of the critters
- If any of the distances are less than the perceptive radius then there is a probability P the observer sees the critter
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
import math


#-----------------------------------------------------------------------------------------------------------------------#
#                                                  SIMULATION SETUP                                                     #
#-----------------------------------------------------------------------------------------------------------------------#

# Parameters
critter_step_length = 3
time_step = 1.0
jump_rate = 1.0
observation_number = 2000
observer_step_length = 1
p_jump = 1 - np.exp(-jump_rate * time_step)
p_observed = 0.8
perceptive_radius = 10
step_count = 100
critter_number = 10

# Functions
def random_walk_1(coords, critter_step_length):
    """
    Simulates a simple discrete-time random walk for the critters. 
    Takes the coordinates of a critter, and outputs its new coordinate.
    Updates original list, not making a new list.
    """
    direction = random.choice(["x", "y"])
    if direction == "x":
        dx = random.choice([-critter_step_length, critter_step_length])
        return coords + np.array([dx, 0])
    else:
        dy = random.choice([-critter_step_length, critter_step_length])
        return coords + np.array([0, dy])

def random_walk_2(coords):
    """A more complicated random walk where the angle of the step is randomised"""
    x, y = list(coords)
    angle = np.random.uniform(0, 2*np.pi)
    x += np.cos(angle)
    y += np.sin(angle)
    return np.array([x, y])

def random_walk_step(coords, step_length, p_jump):
    """Simulated step of a continuous-time random walk"""
    if np.random.rand() > p_jump:
        return coords
    angle = np.random.uniform(0, 2*np.pi)
    dx = step_length * np.cos(angle)
    dy = step_length * np.sin(angle)
    return coords + np.array([dx, dy])

def random_walk_territorial():
    """Similar to above but the critter has a large likelihood of remaining near it's starting position"""
    pass

def simulation(step_count, perceptive_radius, N, critter_step_length, observer_step_length, p_jump):
    """Simulates an observer walking through the environment. Returns number of unique critters observed"""
    # Starting coordinates
    observer_coords = np.array([0, 0])
    critters_coords = np.random.randint(-20, 20, size=(N, 2))

    # Simulation of the environment
    #positions = np.zeros((step_count, N, 2))
    #positions[0] = critters_coords
    critter_found = np.zeros(N)
    found_critter_count = 0
    for _ in range(step_count):
        for i in range(N):
            distance = math.dist(critters_coords[i], observer_coords)
            if distance < perceptive_radius and critter_found[i] == 0:
                if np.random.rand() < p_observed:
                    found_critter_count += 1
                    critter_found[i] = 1
            critters_coords[i] = random_walk_step(critters_coords[i], critter_step_length, p_jump)
        observer_coords[0] += observer_step_length
        #positions[j] = critters_coords
    
    return found_critter_count


#-----------------------------------------------------------------------------------------------------------------------#
#                                               SIMULATION EVALUATION                                                   #
#-----------------------------------------------------------------------------------------------------------------------#

# Get a large dataset of observations
critters_found = np.array([
    simulation(step_count, perceptive_radius, critter_number, critter_step_length, observer_step_length, p_jump) 
    for _ in range(observation_number)
    ])

# Plot a distribution graph
bins = np.arange(0, critter_number + 2) - 0.5

fig, ax = plt.subplots()
ax.hist(critters_found, bins, edgecolor="black")
ax.set_xlabel("Number of critters observed in a single simulation")
ax.set_xticks(np.arange(0, critter_number + 1))
ax.grid(axis="y")
plt.show()

#print(critters_found)
# Plot critter trajectories
# circle = patches.Circle(observer_coords, perceptive_radius, fill=True, alpha = 0.3)
# fig, ax = plt.subplots(figsize = (10,8))
# for i in range(N):
#     ax.plot(positions[:, i, 0], positions[:, i, 1], '-', label=f"Critter {i+1}")
#     ax.scatter(positions[0, i, 0], positions[0, i, 1], s = 40)
#     ax.scatter(positions[-1, i, 0], positions[-1, i, 1], s = 40)
#     ax.scatter(observer_coords[0], observer_coords[1], s = 80)
# ax.add_patch(circle)
# ax.legend()
# plt.show()


"""
EXTENSIONS
- The critters go on a territorial random walk

POSSIBLE THING TO TRY IF NOTHING ELSE TO DO: 
The closer a critter is to the centre of the observer's circle of perception, the higher probability it has of being observed.
"""