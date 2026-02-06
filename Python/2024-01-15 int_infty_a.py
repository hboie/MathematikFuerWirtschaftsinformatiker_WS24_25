import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return 1/xP**2

x = np.arange(-5, 5, 0.01)

fig = plt.figure()
ax = fig.gca()

plt.plot(x, f(x), 'b')

plt.axis((-5,5,-3,3))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.fill_between(x, f(x), where=(1<x), color='g', alpha=.5)

plt.annotate(r'$\frac{1}{x^2}$', (2.5,1.8), fontsize=16, color='b') 

plt.show()