import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (3*xP**3-xP**2+5)/(-2*xP**3+xP)

x_1 = np.arange(-5, -0.71, 0.01)
x_2 = np.arange(-0.68, -0.01, 0.01)
x_3 = np.arange(0.01, 0.68, 0.01)
x_4 = np.arange(0.71, 5, 0.01)

plt.plot(x_1, f(x_1), 'b')
plt.plot(x_2, f(x_2), 'b')
plt.plot(x_3, f(x_3), 'b')
plt.plot(x_4, f(x_4), 'b')

plt.axis((-3,3,-40,40))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-3,3.1,.5))
plt.yticks(np.arange(-40,40.1,5))
plt.grid()

plt.axhline(y=-1.5, color='r', linestyle='--')

plt.annotate(r'$\frac{3x^3-x^2+5}{-2x^2+x}$', (-2.8,-15), fontsize=16, color='b')    

plt.show()