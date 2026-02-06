import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

def f(xP):
    return (2*xP-4)/(xP+3)-1

x_p = np.arange(-10, -3.01, 0.01)
x_n = np.arange(-2.99, 10, 0.01)

plt.plot(x_p, f(x_p), 'b')
plt.plot(x_n, f(x_n), 'b')

plt.axis((-10,10,-30,30))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

x_initial_guess = 2
x_solution = fsolve(f, x_initial_guess)

print(x_solution)


plt.show()
