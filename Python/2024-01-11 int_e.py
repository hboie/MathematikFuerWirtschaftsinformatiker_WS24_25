import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return xP**3-4*xP

x = np.arange(-5, 5, 0.01)

fig = plt.figure()
ax = fig.gca()

plt.plot(x, f(x), 'b')

plt.axis((-5,5,-10,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.fill_between(x, f(x), where=(0<x)&(x<2), color='g', alpha=.5)

plt.annotate(r'$x^3-4x$', (-4,7.5), fontsize=16, color='b') 

plt.show()