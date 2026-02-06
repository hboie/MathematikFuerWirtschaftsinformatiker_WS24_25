import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return 7/(xP-2)-4

x_n = np.arange(-10, 1.99, 0.01)
x_p = np.arange(2.01, 10, 0.01)

plt.plot(x_n, f(x_n), 'b')
plt.plot(x_p, f(x_p), 'b')

plt.axis((-10,10,-30,30))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()


plt.show()
