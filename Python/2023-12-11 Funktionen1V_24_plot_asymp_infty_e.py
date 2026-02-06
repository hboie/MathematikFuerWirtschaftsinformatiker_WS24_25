import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (2*xP-5)/(3-xP)

x_n = np.arange(-10, 2.99, 0.01)
x_p = np.arange(3.01, 10, 0.01)

plt.plot(x_n, f(x_n), 'b')
plt.plot(x_p, f(x_p), 'b')

plt.axis((-10,10,-10,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-10,10.1,2))
plt.yticks(np.arange(-10,10.1,2))
plt.grid()

plt.axhline(y=-2, color='r', linestyle='--')

plt.annotate(r'$\frac{2x-5}{3-x}$', (-8,6), fontsize=16, color='b')    

plt.show()