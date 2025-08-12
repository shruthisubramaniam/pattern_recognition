'''
Unit test for random points
'''

import numpy as np
N = 3 # pick the number of points 

# Create N point unit circle. We want N points around a unit (radius of 1) circle. 
# We will divide the circle up into N points.  

r = np.arange(N)
points = np.exp(2.0*np.pi*1j*r/N) # This is adding points around a unit circle 
# We have put the above into some array
# We will store all of our points in an array called r 

print("Points:", points)