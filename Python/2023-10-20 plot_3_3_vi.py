import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return 9*xP**3-9*xP**2-4*xP

x = np.arange(-10, 10, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-10,10,-30,30))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()


plt.show()
