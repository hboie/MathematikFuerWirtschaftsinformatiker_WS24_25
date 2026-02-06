import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

count = 0

def f(xP):
    return xP**2

def g(xP):
    return np.sqrt(xP)

def h(xP):
    return xP

x_red = np.arange(0, 10, 0.01)

fig = plt.figure()
ax = fig.gca()
ax.set_aspect("equal", adjustable="box")

plt.plot(x_red, f(x_red), 'b')
plt.plot(x_red, g(x_red), 'r')
plt.plot(x_red, h(x_red), 'g', linestyle='--')

plt.axis((0,10,0,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()
    
plt.annotate(r'$x^2$', (4,8), fontsize=16, color='b')    
plt.annotate(r'$x \in \mathbb{R}^+$', (7.5, .5), fontsize=12, color='k')    
plt.annotate(r'$y \in \mathbb{R}^+$', (0.3, 8), fontsize=12, color='k', rotation=90)
plt.annotate(r'$\sqrt{x}$', (6.5,3), fontsize=16, color='r')    

plt.show()

