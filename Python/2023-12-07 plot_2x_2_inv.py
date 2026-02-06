import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

count = 0

def f(xP):
    return 2*xP+2

def g(xP):
    return 0.5*xP-1

def h(xP):
    return xP

x = np.arange(-10, 10, 0.01)

fig = plt.figure()
ax = fig.gca()
ax.set_aspect("equal", adjustable="box")

plt.plot(x, f(x), 'b')
plt.plot(x, g(x), 'r')
plt.plot(x, h(x), 'g', linestyle='--')

plt.axis((-10,10,-10,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()
    
plt.annotate(r'$2x+2$', (-5,3), fontsize=14, color='b')
plt.annotate(r'$\frac{1}{2}x-1$', (5,-2), fontsize=14, color='r')

plt.show()

