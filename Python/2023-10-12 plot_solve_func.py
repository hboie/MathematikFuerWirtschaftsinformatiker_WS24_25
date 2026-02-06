import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

def f(xP):
    return 2**xP + xP**3 - 5*xP + 8

x = np.arange(-10, 10, 0.01)

plt.plot(x, f(x), 'b')

plt.axis((-10,10,-30,30))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.annotate(r'$2^x + x^3 -5x + 8$', (-8,25), fontsize=14, color='b')

x_initial_guess = -2.6
x_solution = fsolve(f, x_initial_guess)

print(x_solution)

plt.annotate('Nullstelle', xy=(x_solution, 0), xytext=(-6, 15), fontsize=14, color='r',
            arrowprops=dict(arrowstyle="->", color='r'))

plt.show()
