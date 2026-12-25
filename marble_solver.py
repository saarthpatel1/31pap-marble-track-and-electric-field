import numpy as np
from marble_typing import MarbleTrack
from scipy.integrate import solve_ivp

GRAV_CONST = 9.81


def ode_rhs(t: float, y: np.ndarray, track: MarbleTrack) -> np.ndarray:
    """Computes the time derivatives of the system state."""
    v_parallel = y[0]
    x = y[1]
    h_prime = track.get_track_slope(np.array([x]))[0]
    dv_parallel_dt = -(5 * GRAV_CONST / 7) * (h_prime / np.sqrt(h_prime**2 + 1))
    dx_dt = v_parallel / np.sqrt(h_prime**2 + 1)
    return np.array([dv_parallel_dt, dx_dt])


def solve_track(track: MarbleTrack, x0: float, t_end: float, dt: float) -> tuple[np.ndarray, np.ndarray]:
    """Solves the equations of motion for a marble on a given track."""
    initial_state = np.array([0.0, x0])
    solution = solve_ivp(fun=lambda t, y: ode_rhs(t, y, track), t_span=(0, t_end), y0=initial_state, method="RK45", rtol=1e-8, max_step=dt)
    return solution.t, solution.y


def calculate_system_energy_per_mass(track: MarbleTrack, solution: np.ndarray) -> np.ndarray:
    """Calculates the total energy per unit mass of the marble at each time step."""
    v_parallel = solution[0]
    x_positions = solution[1]
    heights = track.get_track_height(x_positions)
    kinetic_energy = 0.5 * v_parallel**2
    rotational_energy = 0.2 * v_parallel**2
    potential_energy = GRAV_CONST * heights
    energy_per_mass = kinetic_energy + rotational_energy + potential_energy
    return energy_per_mass
