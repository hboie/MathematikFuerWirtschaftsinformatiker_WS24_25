import numpy as np
import matplotlib.pyplot as plt

def exp(xP):
    return np.exp(xP)

def ln(xP):
    return np.log(xP)

def h(xP):
    return xP

x = np.arange(-6, 6, 0.01)

fig = plt.figure()
ax = fig.gca()
ax.set_aspect("equal", adjustable="box")

plt.plot(x, exp(x), 'b')
plt.plot(x, ln(x), 'r')
plt.plot(x, h(x), 'g', linestyle='--')

plt.axis((-6,6,-6,6))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.annotate(r'$e^x$', (-2,4), fontsize=14, color='b')
plt.annotate(r'$ln(x)$', (3,-2), fontsize=14, color='r')

plt.show()