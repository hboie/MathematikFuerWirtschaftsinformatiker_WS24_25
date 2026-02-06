import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (xP**2-1)/(xP-1)

x_p = np.arange(1.01, 5, 0.01)
x_n = np.arange(-5, 1.01, 0.01)

fig = plt.figure()
ax = fig.gca()

plt.plot(x_p, f(x_p), 'b')
plt.plot(x_n, f(x_n), 'b')

plt.axis((-5,5,-5,5))

ax.set_aspect("equal", adjustable="box")

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-4,4.1,2))
plt.yticks(np.arange(-4,4.1,2))
plt.grid()

plt.annotate(r'$\frac{x^2-1}{x-1}$', (1,4), fontsize=16, color='b')    
plt.annotate(r'$x \in \mathbb{R}\setminus\{1\}$', (1,-1.2), fontsize=12, color='k')

plt.annotate('hebbare Unstetigkeit', xy=(1, 2), xytext=(0.2, 0.5), fontsize=12, color='r',
            arrowprops=dict(arrowstyle="->", color='r'))


plt.show()