'''
Unit test for mid point 
'''

import numpy as np 
import matplotlib.pyplot as plt 
N = 3 

# Creare a unit circle 
r = np.arange(0,N)
points = np.exp(2.0*np.pi*1j*r/N)
print("Points:", points)

# Coordinates of the unit circle 
res = 100 
w = np.arange(0,res)
unit_circle = np.exp(2.0*np.pi*w*1j/res)

# Pick a random point 
pick = np.random.randint(0, N)
pick_point = points[pick]
print("Start:", pick_point)

# Start 
start = 0.1+0.5j

# compute mid point 
vector = (pick_point - start)/2.0
new_point = start + vector 

# Plot 
plt.plot(np.real(unit_circle), np.imag(unit_circle), "b.") # Because it is a complex number, you will get real
# and imaginary 
plt.plot(np.real(points), np.imag(points), "r.")
plt.plot(np.real(pick_point), np.imag(pick_point), "g.")
plt.plot(np.real(start), np.imag(start), "y.")
plt.plot(np.real(new_point), np.imag(new_point), "g.")

plt.show()
print("END")
                