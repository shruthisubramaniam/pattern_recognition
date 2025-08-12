'''
Generate random points and plot 
'''
import numpy as np
import matplotlib.pyplot as plt 

N = 3 # pick the number of points 

# Create N points around a unit circle 
# We want it to lie on the circle so one good way of doing this is to have a lot of points on the circle and
# Just pick 3 of them. 

r = np.arange(N)
points = np.exp(2.0*np.pi*1j*r/N) # This is adding points around a unit circle 
# We have put the above into some array
# We will store all of our points in an array called r 

print("Points:", points)

res = 100 # This means resolution ie 100 points evenly spaced and randomly pick three of them 
w = np.arange(0,100)
unit_circle = np.exp(2.0*np.pi*w*1j/res) # divide them up into 100 sections 

# Now we will pick N random points 
start = np.random.randint(0,N)
start_point = points[start]
print("Start:", start_point)

# Plot 
plt.plot(np.real(unit_circle), np.imag(unit_circle), "b.") # Because it is a complex number, you will get real
# and imaginary 
plt.plot(np.real(points), np.imag(points), "r.")
plt.plot(np.real(start_point), np.imag(start_point), "g.")

plt.show()
print("END")