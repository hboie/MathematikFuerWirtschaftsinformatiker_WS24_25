import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    if xP < 0:
        return -0.1*xP**2+1
    else:
        return xP**2+1
    
x = np.arange(-5, 5, 0.01)

fig = plt.figure()
ax = fig.gca()

plt.plot(x, [f(xI) for xI in x], 'b')

plt.axis((-5,5,-5,5))

ax.set_aspect("equal", adjustable="box")

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-4,4.1,2))
plt.yticks(np.arange(-4,4.1,2))
plt.grid()

plt.annotate(r'$-\frac{1}{10}x^2+1$, für $x<0$', (0.2,-2), fontsize=16, color='b') 
plt.annotate(r'$x^2+1$, für $x\geq 0$', (1.3,-2.8), fontsize=16, color='b') 

plt.show()