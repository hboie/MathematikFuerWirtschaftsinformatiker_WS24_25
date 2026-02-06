import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return np.abs(3*xP+1)-np.abs(5-2*x)-2*x

x = np.arange(-10, 10, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-10,10,-30,30))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()


plt.show()
