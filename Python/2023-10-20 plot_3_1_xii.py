import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return xP/2*np.exp(2*xP)+(xP*np.exp(x))**2-1/(2*np.exp(-2*xP))

x = np.arange(-4, 4, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-4,4,-3,3))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()


plt.show()
