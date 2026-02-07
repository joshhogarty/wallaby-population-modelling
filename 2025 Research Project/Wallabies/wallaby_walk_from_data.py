import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import pandas as pd

df = pd.read_csv("Data/wallaby_153043_data.csv")
#print(df)

x = df["x"].to_numpy(dtype=float)
y = df["y"].to_numpy(dtype=float)

# Optional time column (only used for a text label if present)
#t = df["t"].to_numpy() if "t" in df.columns else np.arange(len(df))

fig, ax = plt.subplots()

pad = 0.05 
xmin, xmax = x.min(), x.max()
ymin, ymax = y.min(), y.max()
dx = (xmax - xmin) if xmax > xmin else 1.0
dy = (ymax - ymin) if ymax > ymin else 1.0

ax.set_xlim(xmin - pad * dx, xmax + pad * dx)
ax.set_ylim(ymin - pad * dy, ymax + pad * dy)
ax.set_aspect("equal", adjustable="box")

ax.set_xlabel("x")
ax.set_ylabel("y")

trail, = ax.plot([], [], lw=2)
point, = ax.plot([], [], marker="o", linestyle="")

time_text = ax.text(0.02, 0.98, "", transform=ax.transAxes, va="top")

def init():
    trail.set_data([], [])
    point.set_data([], [])
    time_text.set_text("")
    return trail, point, time_text

def update(frame):
    trail.set_data(x[:frame+1], y[:frame+1])
    point.set_data([x[frame]], [y[frame]])
    #time_text.set_text(f"t = {t[frame]}")
    return trail, point, time_text

ani = FuncAnimation(
    fig,
    update,
    frames=len(x),
    init_func=init,
    interval=100,
    blit=True
)

plt.show()

#ani.save("wallaby_movement.gif", writer="pillow", fps=10)
#ani.save("wallby_movement.mp4",writer="ffmpeg",fps=10,dpi=200)
