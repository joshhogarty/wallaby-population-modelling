import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

num_steps = 1000

x, y = [0], [0]

for _ in range(num_steps):
    angle = np.random.uniform(0, 2*np.pi)
    x_step, y_step = np.cos(angle), np.sin(angle)
    x.append(x[-1] + x_step)
    y.append(y[-1] + y_step)

fig, ax = plt.subplots()
ax.set_xlim(min(x) - 1, max(x) + 1)
ax.set_ylim(min(y) - 1, max(y) + 1)
ax.set_aspect("equal")
ax.axis("off")

line, = ax.plot([], [], lw=2)
scatter, = ax.plot([], [], "o", markersize=6)

def init():
    line.set_data([], [])
    scatter.set_data([], [])
    return line, scatter

def update(step):
    line.set_data(x[:step], y[:step])
    scatter.set_data([x[step]], [y[step]])
    return line, scatter

ani = animation.FuncAnimation(fig, update, frames=num_steps, init_func=init, interval=50, repeat=False)
plt.show()