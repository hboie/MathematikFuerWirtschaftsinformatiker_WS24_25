import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return 3*xP**2+5

x = np.arange(-5, 5, 0.01)

fig = plt.figure()
ax = fig.gca()

plt.plot(x, f(x), 'b')

plt.axis((-1,2,0,20))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.fill_between(x, f(x), where=(0<x)&(x<1), color='g', alpha=.5)

plt.annotate(r'$3x^2+5$', (.5,17), fontsize=16, color='b') 

plt.show()