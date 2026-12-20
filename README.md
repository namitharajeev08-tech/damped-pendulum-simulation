# Damped Pendulum Simulation

Python simulation of damped pendulum dynamics, developed for my BSc Physics
thesis at Sacred Heart College (Autonomous), Kochi:
*Analyzing Damped Pendulum Dynamics: Computational Simulation vs Experimental Models*.

## What it does
Solves the damped pendulum equation numerically with SciPy's `odeint`:

    θ'' + c·θ' + (g/L)·sin θ = 0

for several damping coefficients (0, 0.2, 0.5, 1.0) and plots angle and
displacement over time. Simulation data is saved to `pendulum_data.txt`.

## Run it
    pip install -r requirements.txt
    python pendulum_simulation.py

## Results
![Angle vs time](figures/angle_vs_time.png)
![Displacement vs time](figures/displacement_vs_time.png)

## Limitations
Air resistance is not modelled separately, and the comparison with the
experimental data (bobs of different mass and length) is qualitative.

## License
MIT
