"""Damped pendulum simulation (BSc Physics thesis, Sacred Heart College, Kochi).

Solves  theta'' + c*theta' + (g/L)*sin(theta) = 0  for several damping
coefficients c, saves the data to a text file and saves two plots.
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Parameters
L = 1.0                                   # Length of the pendulum (m)
g = 9.81                                  # Acceleration due to gravity (m/s^2)
theta0 = np.pi / 4                        # Initial angle (rad)
omega0 = 0.0                              # Initial angular velocity (rad/s)
damping_values = [0.0, 0.2, 0.5, 1.0]     # Damping coefficients
tspan = np.linspace(0, 10, 1000)          # Time span (s)


def ode(y, t, damping):
    theta, omega = y
    return [omega, -g / L * np.sin(theta) - damping * omega]


# Solve for each damping coefficient: [time, horizontal displacement, angle]
results = []
for damping in damping_values:
    sol = odeint(ode, [theta0, omega0], tspan, args=(damping,))
    results.append([tspan, L * np.sin(sol[:, 0]), sol[:, 0]])

# Save data
with open("pendulum_data.txt", "w") as f:
    for damping, data in zip(damping_values, results):
        f.write(f"Damping: {damping}\n")
        f.write("Time\tDisplacement\tAngle\n")
        np.savetxt(f, np.column_stack(data), delimiter="\t", fmt="%.6f")
        f.write("\n")

os.makedirs("figures", exist_ok=True)

# Plot 1: horizontal displacement
plt.figure(figsize=(10, 6))
for damping, data in zip(damping_values, results):
    plt.plot(data[0], data[1], label=f"Damping = {damping}")
plt.title("Pendulum Displacement Over Time")
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.legend()
plt.grid(True)
plt.savefig("figures/displacement_vs_time.png", dpi=150, bbox_inches="tight")

# Plot 2: angle
plt.figure(figsize=(10, 6))
for damping, data in zip(damping_values, results):
    plt.plot(data[0], data[2], label=f"Damping = {damping}", linestyle="--")
plt.title("Pendulum Angle Over Time")
plt.xlabel("Time (s)")
plt.ylabel("Angle (rad)")
plt.legend()
plt.grid(True)
plt.savefig("figures/angle_vs_time.png", dpi=150, bbox_inches="tight")

plt.show()
