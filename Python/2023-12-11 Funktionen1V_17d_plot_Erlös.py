import numpy as np
import matplotlib.pyplot as plt

def p(xP):
    return 35-0.125*xP

def R(xP):
    return p(xP)*x

x = np.arange(0, 100, 0.01)

fig = plt.figure()

plt.plot(x, R(x), 'b')

plt.axis((0,100,0,3000))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('R(x)')
plt.xlabel('x')
plt.xticks(np.arange(0,100.1,10))
plt.yticks(np.arange(0,3000.1,500))
plt.grid()

plt.annotate(r'$R(x)=(35-\frac{1}{8}x)\cdot x$', (10,2200), fontsize=16, color='b') 

plt.show()