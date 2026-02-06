import numpy as np
import matplotlib.pyplot as plt

def p(xP):
    return 35-0.125*xP

x = np.arange(0, 100, 0.01)

fig = plt.figure()

plt.plot(x, p(x), 'b')

plt.axis((0,100,0,40))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('p(x)')
plt.xlabel('x')
plt.xticks(np.arange(0,100.1,10))
plt.yticks(np.arange(0,40.1,5))
plt.grid()

plt.annotate(r'$p(x)=35-\frac{1}{8}x$', (20,20), fontsize=16, color='b') 

plt.show()