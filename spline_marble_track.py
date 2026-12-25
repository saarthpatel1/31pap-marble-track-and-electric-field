from pathlib import Path
import numpy as np
from marble_solver import solve_track
from marble_tracks import SplineMarbleTrack
from marble_visualization import (add_supports_to_plot, plot_animation, plot_marble_course, save_animation)
from matplotlib import pyplot as plt


def execute_task_2_3():
    data = np.loadtxt("marble_track.txt")
    x_supports = data[:, 0]
    y_supports = data[:, 1]
    track = SplineMarbleTrack(x_supports, y_supports)
    x0 = x_supports[0]
    t_end = 10.0
    dt = 0.05
    time, trajectory = solve_track(track, x0, t_end, dt)
    plt.figure()
    plt.plot(time, trajectory[1], label="Marble Position (x(t))", color="blue")
    plt.title("Marble x-Position Over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("x-Position (m)")
    plt.grid(True)
    plt.legend()
    plt.savefig("Task2.3_spline_marble_track.png")
    plt.show()
    fig, ax = plot_marble_course(track, x_start=x_supports[0], x_end=x_supports[-1])
    add_supports_to_plot(ax, x_supports, y_supports)
    plt.show()


if __name__ == "__main__":
    execute_task_2_3()
