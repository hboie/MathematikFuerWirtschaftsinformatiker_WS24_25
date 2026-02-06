import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (3*xP**3-xP**2+5)/(7-2*xP**2)

x_1 = np.arange(-10, -1.88, 0.01)
x_2 = np.arange(-1.86, 1.86, 0.01)
x_3 = np.arange(1.88, 10, 0.01)

plt.plot(x_1, f(x_1), 'b')
plt.plot(x_2, f(x_2), 'b')
plt.plot(x_3, f(x_3), 'b')

plt.axis((-10,10,-20,20))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-10,10.1,2))
plt.yticks(np.arange(-20,20.1,5))
plt.grid()

plt.annotate(r'$\frac{3x^3-x^2+5}{7-2x^2}$', (-9,-7), fontsize=16, color='b')    

plt.show()