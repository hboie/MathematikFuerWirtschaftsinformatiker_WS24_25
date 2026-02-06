import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return abs(xP)

x = np.arange(-5, 5, 0.01)

fig = plt.figure()
ax = fig.gca()

plt.plot(x, f(x), 'b')

plt.axis((-5,5,-5,5))

ax.set_aspect("equal", adjustable="box")

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-4,4.1,2))
plt.yticks(np.arange(-4,4.1,2))
plt.grid()

plt.annotate(r'$|x|$', (1,4), fontsize=16, color='b') 

plt.show()