import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (2*xP-1)/(xP**2-2*xP-1)

x_1 = np.arange(-10, -0.42, 0.01)
x_2 = np.arange(-0.40, 2.4, 0.01)
x_3 = np.arange(2.5, 10, 0.01)

plt.plot(x_1, f(x_1), 'b')
plt.plot(x_2, f(x_2), 'b')
plt.plot(x_3, f(x_3), 'b')

plt.axis((-10,10,-10,10))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-10,10.1,2))
plt.yticks(np.arange(-10,10.1,2))
plt.grid()

plt.annotate(r'$\frac{2x-1}{x^2-2x-1}$', (-8,7), fontsize=16, color='b')    

plt.show()