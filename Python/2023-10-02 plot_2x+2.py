import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return 2*xP+2

x = np.arange(-10, 10, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-10,10,-10,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.annotate(r'$2x+2$', (4,6), fontsize=14, color='b')

plt.show()