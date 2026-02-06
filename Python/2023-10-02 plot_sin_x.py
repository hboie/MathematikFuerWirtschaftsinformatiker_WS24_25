import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return np.sin(xP)

x = np.arange(-7, 7, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-7,7,-1.5,1.5))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.annotate(r'$\sin{x}$', (3,1.2), fontsize=14, color='b')

plt.show()