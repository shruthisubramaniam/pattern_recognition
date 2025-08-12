'''
Chaos game script 

What is the chaos game:
- pick a set of fixed anchor points (usually the vertices)
of a polygon (in our case a circle and in our case N = 3)
- start from any point in the plane 
- randomly choose one of the points in the fixed set 
- move a fixed fraction away from current point towards fixed set point 
(in our case midway)
- plot the new point and make it the current point 
- then repeat (randomly choosing another of the fixed points as the point)

The plotted points don’t fill the whole polygon; they accumulate on a fractal attractor.

For N = 3 (triangle) and step ½, the attractor is the Sierpiński triangle.
'''
import numpy as np 
import matplotlib.pyplot as plt 
N = 3 # Set number of vertices around the circle 

# Creare a unit circle 
r = np.arange(0,N) # r = [0, 1, 2] 
points = np.exp(2.0*np.pi*1j*r/N) # This is the Nth root of unity. 
# In other words, N equally spaced spoints on the unit circle in the complex plane 
# note, 2pi is how many radians a full circle is. 
print("Points:", points) # Printing what these points are (their coordinates on the complex plane)

# Coordinates of the unit circle 
res = 100 #defining a variable res 
w = np.arange(0,res) # an array from [0, 99]
unit_circle = np.exp(2.0*np.pi*w*1j/res) # Creating a unit circle with 100 points 

# Start
start = 0.1+0.5j #This is defining the start point 

# We need to repeatedly do a random process 

def compute_new_random_location(startloc):
    rand_location = np.random.randint(0,N) # pick one of the random vertices 
    #print(rand_location, points[rand_location])
    vector = (points[rand_location] - startloc)/2.0 # Compute the vectore from the start point to the vertices and half it 
    # thus giving the midway point 
    new_point = startloc + vector # the define the new point to be midpoint calculated (ie the vector)
    return new_point, points[rand_location] # returning the new point and the vertex chosen. 

# Compute the chaos game 
iterations = 1000 # running for many iterations 

# Plot 
plt.plot(np.real(unit_circle), np.imag(unit_circle), "b.") # Because it is a complex number, you will get real
# and imaginary 
plt.plot(np.real(points), np.imag(points), "r.")
plt.plot(np.real(start), np.imag(start), "y.")


next_point = start # 
for i in range(iterations): # for each iteration number 
    next_point, rand_location = compute_new_random_location(next_point) # next point and random location point is chosen after each iteration 
    # when put through the function 
    plt.plot(np.real(next_point), np.imag(next_point), "b.") # plotting each next point 

plt.show()
print("END")
