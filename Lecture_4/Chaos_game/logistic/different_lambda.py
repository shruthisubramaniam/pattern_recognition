'''
Seeing how the population changes for different 
fertility rates (lambda)
'''
import numpy as np 
import matplotlib.pyplot as plt

def logistic(r, x):
    return r * x * (1-x) # r will be the fertility rate, x = death rate, 1-x = birth rate. 

N = 1000 # number of iterations (seeing for 1000 years)
last = 100 
lambdaSteps = 10000 # how many points ou want to take (ie split 0.6 to 3.5 by 10000 pooints)
Lambdas = np.linspace(0.6, 3.5, lambdaSteps) # lambdas start from 0.6 all the way  up to 3
x = 0.5 * np.ones_like(lambdaSteps)

fig = plt.figure(figsize = (16,8))

for i in np.arange(N):
    x = logistic(Lambdas, x)

    if i >= (N - last):
        plt.plot(Lambdas, x, ",k", alpha = 0.25)

plt.xlim(2,6)
plt.show()

# Through this we see that we get chaos. 
# Somewhere out of nowhere you will get a random number 
# Even witha simple equation, complexity can be created. 
# This equation is embedded in the mandelbrot set.
# It is embedded in a fractal. 
# Even if you make the equation more complicated, it still does chaos 
# So at a certain fertility rate, it will be difficult to predict the population. 