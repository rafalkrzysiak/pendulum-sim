import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# -- Parameters
c = 0.5  # damping coefficient
m = 10.0  # mass
l = 1.0  # length of the pendulum
g = 9.81  # gravitational acceleration
dt = 0.01  # time step
T = 100.0  # total time
N = int(T / dt)  # number of time steps

# Initialize arrays
theta = np.zeros(N)  # angle array
omega = np.zeros(N)  # angular velocity array
theta[0] = np.pi / 4  # initial angle (45 degrees)
omega[0] = 0.0  # initial angular velocity

# -- Natural frequency and damping ratio
omega_n = np.sqrt(g / l)
zeta = c / (2 * m * omega_n)
print(f"Natural frequency (omega_n): {omega_n:.4f} rad/s")
print(f"Damping ratio (zeta): {zeta:.4f}")

if zeta < 1:
    print("System is underdamped (oscillates with decay)")
elif zeta == 1:
    print("System is critically damped")
else:
    print("System is overdamped")

# -- Simulation loop using Euler method
for k in range(N - 1):
    # Calculate angular acceleration from equation of motion
    # I*alpha = -m*g*l*theta - c*omega
    # Since I = m*l^2, alpha = -(g/l)*theta - (c/m)*omega
    alpha = -(g / l) * theta[k] - (c / m) * omega[k]

    # Update velocity and position
    omega[k + 1] = omega[k] + alpha * dt
    theta[k + 1] = theta[k] + omega[k + 1] * dt

print(f"\nSimulation complete. Running animation...")

# -- Create animation
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)
ax.set_xlabel('x (m)')
ax.set_ylabel('y (m)')
ax.set_title(f'Damped Pendulum Animation (ζ={zeta:.3f})')

# Draw pivot point
ax.plot(0, 0, 'ko', markersize=8)

# Pendulum elements
line, = ax.plot([], [], 'o-', lw=2, markersize=15, color='blue')
trace, = ax.plot([], [], '-', lw=1, alpha=0.3, color='red')

# Info text displays
time_text = ax.text(0.02, 0.98, '', transform=ax.transAxes, fontsize=10)
angle_text = ax.text(0.02, 0.94, '', transform=ax.transAxes, fontsize=10)
ke_text = ax.text(0.02, 0.90, '', transform=ax.transAxes, fontsize=10)
pe_text = ax.text(0.02, 0.86, '', transform=ax.transAxes, fontsize=10)
te_text = ax.text(0.02, 0.82, '', transform=ax.transAxes, fontsize=10, fontweight='bold')

# For trace of pendulum bob
trace_x, trace_y = [], []

def init():
    line.set_data([], [])
    trace.set_data([], [])
    time_text.set_text('')
    angle_text.set_text('')
    ke_text.set_text('')
    pe_text.set_text('')
    te_text.set_text('')
    return line, trace, time_text, angle_text, ke_text, pe_text, te_text

def animate(i):
    # Sample every few frames for smoother animation
    frame = i * 5  # Adjust this to speed up/slow down
    if frame >= len(theta):
        frame = len(theta) - 1

    # Calculate pendulum position
    x = l * np.sin(theta[frame])
    y = -l * np.cos(theta[frame])

    # Update pendulum line (from pivot to bob)
    line.set_data([0, x], [0, y])

    # Add to trace
    trace_x.append(x)
    trace_y.append(y)

    # Keep only last 100 points in trace
    if len(trace_x) > 100:
        trace_x.pop(0)
        trace_y.pop(0)

    trace.set_data(trace_x, trace_y)

    # Calculate energies
    # Kinetic energy: KE = (1/2) * I * omega^2 = (1/2) * m * l^2 * omega^2
    KE = 0.5 * m * l**2 * omega[frame]**2

    # Potential energy: PE = m * g * l * (1 - cos(theta))
    # Taking equilibrium (theta=0) as reference where PE=0
    PE = m * g * l * (1 - np.cos(theta[frame]))

    # Total energy
    TE = KE + PE

    # Update text
    time_text.set_text(f'Time: {frame * dt:.2f} s')
    angle_text.set_text(f'Angle: {np.degrees(theta[frame]):.1f}°')
    ke_text.set_text(f'KE: {KE:.2f} J')
    pe_text.set_text(f'PE: {PE:.2f} J')
    te_text.set_text(f'Total E: {TE:.2f} J')

    return line, trace, time_text, angle_text, ke_text, pe_text, te_text

# Create animation
anim = FuncAnimation(fig, animate, init_func=init,
                     frames=N, interval=20, blit=True, repeat=True)

plt.show()
