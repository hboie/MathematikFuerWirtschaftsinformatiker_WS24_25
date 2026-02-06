import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (5*xP**2-37)/(xP-1)-4*xP-2

x1 = np.arange(-10, 0.99, 0.01)
x2 = np.arange(1.01, 10, 0.01)

plt.plot(x1, f(x1), 'b')
plt.plot(x2, f(x2), 'b')

plt.axis((-10,10,-30,30))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()


plt.show()
