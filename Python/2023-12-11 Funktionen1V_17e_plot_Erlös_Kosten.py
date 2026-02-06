import numpy as np
import matplotlib.pyplot as plt

def p(xP):
    return 35-0.125*xP

def R(xP):
    return p(xP)*x

def C(xP):
    return 22+25*xP-0.25*xP**2+0.002*xP**3

x = np.arange(0, 100, 0.01)

fig = plt.figure()

plt.plot(x, R(x), 'b')
plt.plot(x, C(x), 'g')

plt.axis((0,100,0,3000))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('R(x) und C(x)')
plt.xlabel('x')
plt.xticks(np.arange(0,100.1,10))
plt.yticks(np.arange(0,3000.1,500))
plt.grid()

plt.annotate(r'$R(x)=(35-\frac{1}{8}x)\cdot x$', (3,2200), fontsize=16, color='b') 
plt.annotate(r'$C(x)=22+25x-\frac{1}{4}x^2+\frac{1}{500}x^3$', (31,300), fontsize=16, color='g')

plt.show()