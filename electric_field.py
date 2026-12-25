import numpy as np

K_COULOMB = 8.99e9
ELEM_CHARGE = 1.602e-19


def random_position(domain_x: float, domain_y: float, rng: np.random.Generator) -> tuple[float, float]:
    """Generate a random position within the domain."""
    x = rng.uniform(0, domain_x)
    y = rng.uniform(0, domain_y)
    return x, y


def sample_random_positions(num_particles: int, domain: tuple[float, float], rng: np.random.Generator) -> list[tuple[float, float]]:
    """Generate a list of random positions for a number of particles."""
    domain_x, domain_y = domain
    return [random_position(domain_x, domain_y, rng) for _ in range(num_particles)]


def sample_random_charge(num_particles: int, rng: np.random.Generator) -> list[str]:
    """Generate a list of random charges, positive or negative."""
    return ["positive" if rng.random() > 0.5 else "negative" for _ in range(num_particles)]


def electric_field(position: tuple[float, float], charge: str, X: np.ndarray, Y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Calculate the electric field at points due to a single charge."""
    dx = X - position[0]
    dy = Y - position[1]
    r_squared = dx**2 + dy**2
    r = np.sqrt(r_squared)
    r[r == 0] = np.inf
    q = ELEM_CHARGE if charge == "positive" else -ELEM_CHARGE
    factor = K_COULOMB * q / r_squared
    Ex = factor * dx / r
    Ey = factor * dy / r
    return Ex, Ey


def calculate_electric_field(positions: list[tuple[float, float]], charges: list[str], X: np.ndarray, Y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Calculate the total electric field due to all of the charges."""
    Ex_total = np.zeros_like(X)
    Ey_total = np.zeros_like(Y)
    for position, charge in zip(positions, charges):
        Ex, Ey = electric_field(position, charge, X, Y)
        Ex_total += Ex
        Ey_total += Ey
    return Ex_total, Ey_total
