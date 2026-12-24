# Import useful Libraries
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

# Constants
g = 9.8 # [m/s**2]
L = 2   # [m]
theta0 = 0*np.pi / 4 # [rad]
omega0 = 1   # [rad/s]

# This is the function of theta double dot, or here omega prime
# This is solved from the EL equation for the Lagrangian of the simple pendulum which generates the EoM
def deriv(t, y):
    theta, omega = y
    dtheta = omega
    domega = -(g/L)*np.sin(theta)
    return [dtheta, domega]
# This is the solver for the equation of motion
# It takes an initial condition, theta0, omega0 over a time span

sol = solve_ivp(fun = deriv, t_span = (0, 10), y0 = [theta0, omega0], t_eval = np.linspace(0, 10, 301))

# Using the sol variable and defining outputs
t = sol.t           # The time array for the solution
theta = sol.y[0]    # Numerical values for angular displacement, theta
omega = sol.y[1]

# Plot the values of time versus position
#plt.plot(t, theta)
#plt.xlabel("Time (s)")
#plt.ylabel("Theta (rad)")
#plt.show()

# Lets plot a phase diagram for theta versus omega
#plt.plot(theta, omega)
#plt.xlabel("Theta (rad)")
#plt.ylabel("Omega (rad/s)")
#plt.show()

# Define the cartesian coodrinates for the angular displacement
x = L * np.sin(theta)
y = -L * np.cos(theta)

# Create the plot for the pendulum
fig, ax = plt.subplots()
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_xlim(-(1.25 * L),(1.25 * L) )
ax.set_ylim(-(1.25 * L), (1.25 * L))

ax.set_aspect("equal")
bob, = ax.plot([], [], "o--") # This makes the visual bob

# These are the variables which will update on the screen
live = ax.text(0.05, 0.95, "", transform = ax.transAxes, va = "top")
# These are the labes for the initial values
ax.text(0.95, 0.95, rf"$\theta_0$ = {theta0*(180/np.pi):0.1f}$^\circ$",
    transform = ax.transAxes, va = "top", ha = "right", fontsize = 8)

ax.text(0.95, 0.90, rf"$\omega_0$ = {omega0*(180/np.pi):0.1f} $\frac{{deg}}{{s}}$",
    transform = ax.transAxes, va = "top", ha = "right", fontsize = 8)

# The function which updates the position of the bob, and subsequently the labels for t, theta and omega
def update(i):
    bob.set_data([0, x[i]], [0, y[i]])
    live.set_text(f"t: {t[i]:.2f} s" "\n"
                 rf"$\theta$ = {theta[i]*(180/np.pi):0.1f}$^\circ$" "\n"
                  rf"$\omega$ = {omega[i]*(180/np.pi):0.1f} $\frac{{deg}}{{s}}$" 
                  )
    return bob, live
# Animating function
anim = FuncAnimation(fig, update, frames = len(t), interval = 1000*(t[1]-t[0]))
plt.show()