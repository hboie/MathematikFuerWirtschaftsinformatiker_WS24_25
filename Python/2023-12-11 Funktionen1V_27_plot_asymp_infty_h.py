import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (3*xP**3-7)/(xP+5)

x_1 = np.arange(-20, -5.01, 0.01)
x_2 = np.arange(-4.99, 25, 0.01)

plt.plot(x_1, f(x_1), 'b')
plt.plot(x_2, f(x_2), 'b')

plt.axis((-20,25,-1000,1000))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-20,25.1,5))
plt.yticks(np.arange(-1000,1000.1,200))
plt.grid()

plt.annotate(r'$\frac{3x^3-7}{x+5}$', (-15,-600), fontsize=16, color='b')    

plt.show()