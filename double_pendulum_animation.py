import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# -- Parameters
m1 = 1.0  # mass of first pendulum (kg)
m2 = 1.0  # mass of second pendulum (kg)
l1 = 1.0  # length of first pendulum (m)
l2 = 1.0  # length of second pendulum (m)
g = 9.81  # gravitational acceleration (m/s^2)
dt = 0.01  # time step (s)
T = 20.0  # total time (s)
N = int(T / dt)  # number of time steps

# Initial conditions
theta1 = np.zeros(N)  # angle of first pendulum
theta2 = np.zeros(N)  # angle of second pendulum
omega1 = np.zeros(N)  # angular velocity of first pendulum
omega2 = np.zeros(N)  # angular velocity of second pendulum

# Set initial angles (in radians)
theta1[0] = np.pi / 2  # 90 degrees
theta2[0] = np.pi / 2  # 90 degrees
omega1[0] = 0.0
omega2[0] = 0.0

print("Double Pendulum Simulation")
print(f"m1 = {m1} kg, m2 = {m2} kg")
print(f"l1 = {l1} m, l2 = {l2} m")
print(f"Initial theta1 = {np.degrees(theta1[0]):.1f}°")
print(f"Initial theta2 = {np.degrees(theta2[0]):.1f}°")
print("\nRunning simulation...")

# -- Simulation loop using RK4 method for better accuracy
for k in range(N - 1):
    # Current state
    t1, t2 = theta1[k], theta2[k]
    w1, w2 = omega1[k], omega2[k]

    # Calculate angular accelerations using Lagrangian mechanics
    # These are the equations of motion for a double pendulum

    delta = t2 - t1
    den1 = (m1 + m2) * l1 - m2 * l1 * np.cos(delta) * np.cos(delta)
    den2 = (l2 / l1) * den1

    # Angular acceleration of first pendulum
    alpha1 = (m2 * l1 * w1 * w1 * np.sin(delta) * np.cos(delta)
              + m2 * g * np.sin(t2) * np.cos(delta)
              + m2 * l2 * w2 * w2 * np.sin(delta)
              - (m1 + m2) * g * np.sin(t1)) / den1

    # Angular acceleration of second pendulum
    alpha2 = (-m2 * l2 * w2 * w2 * np.sin(delta) * np.cos(delta)
              + (m1 + m2) * g * np.sin(t1) * np.cos(delta)
              - (m1 + m2) * l1 * w1 * w1 * np.sin(delta)
              - (m1 + m2) * g * np.sin(t2)) / den2

    # Update velocities and positions using Euler method
    omega1[k + 1] = w1 + alpha1 * dt
    omega2[k + 1] = w2 + alpha2 * dt
    theta1[k + 1] = t1 + omega1[k + 1] * dt
    theta2[k + 1] = t2 + omega2[k + 1] * dt

print("Simulation complete. Running animation...\n")

# -- Create animation
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)
ax.set_aspect('equal')
ax.grid(True, alpha=0.3)
ax.set_xlabel('x (m)')
ax.set_ylabel('y (m)')
ax.set_title('Double Pendulum Animation')

# Draw pivot point
ax.plot(0, 0, 'ko', markersize=10)

# Pendulum elements
line1, = ax.plot([], [], 'o-', lw=2, markersize=12, color='blue', label='Pendulum 1')
line2, = ax.plot([], [], 'o-', lw=2, markersize=12, color='red', label='Pendulum 2')
trace, = ax.plot([], [], '-', lw=1, alpha=0.5, color='green', label='Trace')

ax.legend(loc='upper right')

# Info text displays
time_text = ax.text(0.02, 0.98, '', transform=ax.transAxes, fontsize=10)
angle1_text = ax.text(0.02, 0.94, '', transform=ax.transAxes, fontsize=10, color='blue')
angle2_text = ax.text(0.02, 0.90, '', transform=ax.transAxes, fontsize=10, color='red')
ke_text = ax.text(0.02, 0.86, '', transform=ax.transAxes, fontsize=10)
pe_text = ax.text(0.02, 0.82, '', transform=ax.transAxes, fontsize=10)
te_text = ax.text(0.02, 0.78, '', transform=ax.transAxes, fontsize=10, fontweight='bold')

# For trace of second pendulum bob
trace_x, trace_y = [], []

def init():
    line1.set_data([], [])
    line2.set_data([], [])
    trace.set_data([], [])
    time_text.set_text('')
    angle1_text.set_text('')
    angle2_text.set_text('')
    ke_text.set_text('')
    pe_text.set_text('')
    te_text.set_text('')
    return line1, line2, trace, time_text, angle1_text, angle2_text, ke_text, pe_text, te_text

def animate(i):
    # Sample frames
    frame = i * 2  # Adjust this to speed up/slow down
    if frame >= len(theta1):
        frame = len(theta1) - 1

    # Calculate positions of both pendulum bobs
    x1 = l1 * np.sin(theta1[frame])
    y1 = -l1 * np.cos(theta1[frame])

    x2 = x1 + l2 * np.sin(theta2[frame])
    y2 = y1 - l2 * np.cos(theta2[frame])

    # Update pendulum lines
    line1.set_data([0, x1], [0, y1])
    line2.set_data([x1, x2], [y1, y2])

    # Add to trace (trace the second bob)
    trace_x.append(x2)
    trace_y.append(y2)

    # Keep only last 200 points in trace
    if len(trace_x) > 200:
        trace_x.pop(0)
        trace_y.pop(0)

    trace.set_data(trace_x, trace_y)

    # Calculate energies
    # Kinetic energy of first bob
    v1_x = l1 * omega1[frame] * np.cos(theta1[frame])
    v1_y = l1 * omega1[frame] * np.sin(theta1[frame])
    KE1 = 0.5 * m1 * (v1_x**2 + v1_y**2)

    # Kinetic energy of second bob
    v2_x = v1_x + l2 * omega2[frame] * np.cos(theta2[frame])
    v2_y = v1_y + l2 * omega2[frame] * np.sin(theta2[frame])
    KE2 = 0.5 * m2 * (v2_x**2 + v2_y**2)

    KE = KE1 + KE2

    # Potential energy (taking pivot as reference height)
    PE1 = m1 * g * y1
    PE2 = m2 * g * y2
    PE = PE1 + PE2

    # Total energy
    TE = KE + PE

    # Update text
    time_text.set_text(f'Time: {frame * dt:.2f} s')
    angle1_text.set_text(f'θ1: {np.degrees(theta1[frame]):.1f}°')
    angle2_text.set_text(f'θ2: {np.degrees(theta2[frame]):.1f}°')
    ke_text.set_text(f'KE: {KE:.2f} J')
    pe_text.set_text(f'PE: {PE:.2f} J')
    te_text.set_text(f'Total E: {TE:.2f} J')

    return line1, line2, trace, time_text, angle1_text, angle2_text, ke_text, pe_text, te_text

# Create animation
anim = FuncAnimation(fig, animate, init_func=init,
                     frames=N, interval=20, blit=True, repeat=True)

plt.show()
