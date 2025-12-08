# pendulum-sim

# Mathematical Derivation of Damped Pendulum

## 1. Physical Setup
- Mass $m$ at the end of a rigid rod of length $l$
- Angular displacement $\theta$ from vertical equilibrium
- Damping coefficient $c$ (opposes motion)
- Moment of inertia: $I = ml^2$

## 2. Torque Analysis

**Gravitational torque** (restoring):
$$\tau_g = -mgl\sin(\theta)$$

**Damping torque** (opposes motion):
$$\tau_d = -c\omega = -c\dot{\theta}$$

## 3. Equation of Motion

Using Newton's rotational law: $I\ddot{\theta} = \sum \tau$

$$ml^2 \ddot{\theta} = -mgl\sin(\theta) - c\dot{\theta}$$

Dividing by $ml^2$:

$$\ddot{\theta} = -\frac{g}{l}\sin(\theta) - \frac{c}{ml^2}\dot{\theta}$$

Let $b = \frac{c}{ml^2}$ (damping per unit inertia), then:

$$\ddot{\theta} = -\frac{g}{l}\sin(\theta) - b\dot{\theta}$$

## 4. Small Angle Approximation (Linear Case)

For small angles: $\sin(\theta) \approx \theta$

$$\ddot{\theta} + b\dot{\theta} + \frac{g}{l}\theta = 0$$

Standard form: $\ddot{\theta} + 2\zeta\omega_n\dot{\theta} + \omega_n^2\theta = 0$

Where:
- Natural frequency: $\omega_n = \sqrt{\frac{g}{l}}$
- Damping coefficient: $b = 2\zeta\omega_n$
- Damping ratio: $\zeta = \frac{b}{2\omega_n} = \frac{c}{2ml^2\omega_n} = \frac{c}{2ml\sqrt{gl}}$

Simplifying: $\zeta = \frac{c}{2m\omega_n l} = \frac{c}{2\sqrt{mgl^3}}$

## 5. Implementation Note

In the code, we use $c$ directly as the damping coefficient and calculate:
- $\alpha = -\frac{g}{l}\sin(\theta) - \frac{c}{ml^2}\omega$

For simplicity, you can define $c$ such that the effective damping is $\frac{c}{m}$ by setting $l=1$.

## 6. Numerical Solution (Semi-Implicit Euler Method)

Convert second-order ODE to system of first-order ODEs:

$$\dot{\theta} = \omega$$
$$\dot{\omega} = -\frac{g}{l}\sin(\theta) - \frac{c}{ml^2}\omega$$

**Discretization:**

$$\omega_{k+1} = \omega_k + \alpha_k \cdot \Delta t$$
$$\theta_{k+1} = \theta_k + \omega_{k+1} \cdot \Delta t$$

where $\alpha_k = -\frac{g}{l}\sin(\theta_k) - \frac{c}{ml^2}\omega_k$

## 7. Damping Behavior

- **Underdamped** ($\zeta < 1$): Oscillates with decaying amplitude
- **Critically damped** ($\zeta = 1$): Fastest return without oscillation
- **Overdamped** ($\zeta > 1$): Slow return without oscillation