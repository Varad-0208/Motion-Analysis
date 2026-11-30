import math
import numpy as np
from scipy import constants
import matplotlib.pyplot as plt

# Input
ta = float(input("Enter the time:"))
Thrust = float(input("Enter the thrust:"))

# Constants and lists
h = 0
v = 0
dt = 0.0001
k = 0.2
t = 0
m = 150
velocity = []
height = []
time = []
M_earth = 5.972 * 10**24
R_earth = 6.371 * 10**6
v_thrust = 0

# Calculation of height and velocity
while h >= 0:
 if(t < ta):
  g=(constants.G)*(M_earth)/(R_earth + h)**2
  Force = Thrust - m*g - k*v*abs(v)
  if Force <= 0:
    print("Greater thrust is required!!")
  a = Force/m
  v= v + a*dt
  h = h + v*dt
  t = t + dt
  height.append(h)
  velocity.append(v)
  time.append(t)
 else: 
  g = (constants.G)*(M_earth)/(R_earth + h)**2
  Force =  - m*g - k*v*abs(v)
  a = Force/m
  v = v + a*dt
  h = h + v*dt
  t = t + dt
  height.append(h)
  velocity.append(v)
  time.append(t)
 
 
# graph plotting
fig,ax = plt.subplots(3,1)

ax[0].plot(time,velocity)
ax[0].set_xlabel("Time")
ax[0].set_ylabel("Velocity")
ax[0].grid(True)

ax[1].plot(time,height)
ax[1].set_xlabel("Time")
ax[1].set_ylabel("Height")
ax[1].grid(True)

ax[2].plot(height,velocity)
ax[2].set_xlabel("height")
ax[2].set_ylabel("Velocity")
ax[2].grid(True)


plt.show()