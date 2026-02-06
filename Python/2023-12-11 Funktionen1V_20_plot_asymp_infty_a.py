import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return xP**3-2*xP**2-5*xP+6

x = np.arange(-10, 10, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-10,10,-10,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-10,10.1,2))
plt.yticks(np.arange(-10,10.1,2))
plt.grid()

plt.annotate(r'$x^3-2x^2-5x+6$', (0.3,-8), fontsize=16, color='b')    

plt.show()