# Marble-track dynamics and electric field

Individual coursework from **31PAP Programming for Applied Physics (2024-2)** at TU/e, Assignment 4 (submitted December 2024), originally submitted on TU/e GitLab and copied here in December 2026 with only light formatting changes.

## What the code does

- `marble_solver.py` sets up the equations of motion for a rolling marble on a track and integrates them with SciPy's `solve_ivp` (RK45). It also calculates the total energy per unit mass, including translational and rotational kinetic energy and gravitational potential energy.
- `spline_marble_track.py` loads track support points, builds the spline track, solves the motion and plots the marble position over time and the track itself.
- `electric_field.py` samples random point-charge positions and signs, then calculates the electric field of a single charge and the total field of all charges on a grid using Coulomb's law.

## Notes

Python with NumPy, SciPy and Matplotlib is required. The course-provided template modules (`marble_tracks`, `marble_typing`, `marble_visualization`), track data, assignment brief and tests are not republished here, so the marble-track script will not run standalone without them.
