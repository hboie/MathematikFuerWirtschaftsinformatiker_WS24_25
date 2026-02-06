import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return 2*np.exp(2*xP)-np.exp(xP-2)

x = np.arange(-10, 5, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-10,5,-10,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()


plt.show()
