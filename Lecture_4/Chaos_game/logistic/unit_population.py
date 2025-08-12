'''
Unit test for computing the logistic equation 
'''

import numpy as np 
import matplotlib.pyplot as plt

# We will look at a very simple equation to do 
# With birth rates and death rates of rabbits. 
# For exaple the death rate is every year half of the rabbits die 
# But there is also a birth rate so maybe every year the birth rate is 10%
# based on the brith rate and the death rate fractions, 
# what will the population look like over time. 

# So let us look at the logistic map - we will look at 
# a simple non linear equation that looks at populations 
# P = lambda*D*B where D is the death rate and B is the birth date 
# you can make D and B relate to eachother so D = (1 - B)
# The parameter lambda is the fertility of the rabbits

N = 30 # this is the number of iterations - how far into the future 
x = 0.5  # Start off with a birth or death rate
# Here we are considering x to be the death rate. since we are making the 
# birth and death rate related to eachother, then from x, we can calculate the birth rate.  
Lambda = 0.65 # We want to study what happens to the fertility rate 
# and how the fertility rate is going to effcet an d model the population of the rabbits 
n = np.arange(N) # We are running this till time point n 
X = np.zeros(N) # an array containing 30 zeros. 

# Now we are going to set a value for every 0 in the array 
for i in n: # for every iteration 
    x = Lambda * x * (1-x)
    X[i] = x # place it into empty array X 

# plot 
plt.plot(n, X, "-r")
plt.show()

# Through the plot you see that you start out with a certain 
# number of rabbits but with a lambda of 0.65, you run out of rabbits 
# When you make lambda = 2.3 you get rabbits that die but then it stabilises 
# But when you make lambda 3.2, you get every year, a different population of rabbits 
# one year is high, andother year it is low but it flucuates between 
# those two points 
# We see these weird flucations. so Now let us see what happens for many different 
# Lambda but we can plot it for a range of different lambda 