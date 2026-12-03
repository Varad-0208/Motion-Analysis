import math
import numpy as np
from scipy import constants
import matplotlib.pyplot as plt

# Input
ta = float(input("Enter the time:"))
Thrust = float(input("Enter the thrust:"))
theta = float(input("Enter the angle of thrust in degrees:"))


# Constants and lists
y = 0
x = 0
v = 0
dt = 0.0001
Cd = 0.01
Area = 1
t = 0
m = 150
theta_rad = math.radians(theta)
sin = math.sin(theta_rad)
cos = math.cos(theta_rad)
tan = math.tan(theta_rad)
sin2 = math.sin(2 * theta_rad)
v_x = v*cos
v_y = v*sin
velocity_x = []
velocity_y = []
height = []
distance = []
time = []
M_earth = 5.972 * 10**24
R_earth = 6.371 * 10**6


# Defining the function for velocity
def V(v_x, v_y):
  return math.sqrt(v_x**2 + v_y**2)


# Defining the function to incorporate the change in the density of air with height
def air_density(y):
  
  if y < 11000: # Troposphere
    T = 15.04 - 0.00649*y
    P = 101.29 * ((T + 273.1)/288.08)**5.256
    rho = P/(0.2869*(T + 273.1))

  elif 11000 <= y < 25000: # Lower Stratosphere
    T = -56.46
    P = 22.65 * math.exp(1.73 - 0.000157*y)
    rho = P/(0.2869*(T + 273.1))

  elif 25000 <= y : # Upper Stratosphere
    T = -131.21 + 0.00299*y
    P = 2.488 * ((T + 273.1)/216.6)**-11.388
    rho = P/(0.2869*(T + 273.1))
    
  return rho

# Calculation of height and velocity
while y >= 0:
 powered = t<ta

 g=(constants.G)*(M_earth)/(R_earth + y)**2
 rho = air_density(y)
 speed = V(v_x, v_y)

 Drag_x = 0.5*Cd*Area*rho*v_x*speed
 Drag_y = 0.5*Cd*Area*rho*v_y*speed

 if powered:
   Thrust_x = Thrust*cos
   Thrust_y = Thrust*sin
 else:
    Thrust_x = 0
    Thrust_y = 0

 Force_x = Thrust_x - Drag_x
 Force_y = Thrust_y - Drag_y - m*g

 a_x = Force_x/m
 a_y = Force_y/m

 v_x = v_x + a_x*dt
 v_y = v_y + a_y*dt

 x = x + v_x*dt
 y = y + v_y*dt
 t = t + dt

 height.append(y)
 distance.append(x)
 velocity_y.append(v_y) 
 velocity_x.append(v_x)
 time.append(t)


# graph plotting

plt.plot(time, height)
plt.xlabel("Time")
plt.ylabel("Height")
plt.title("Rocket Trajectory")
plt.grid(True)

plt.show()
