import numpy as np
import matplotlib.pyplot as plt

def Ep(xP):
    return 995-4*xP

def Kp(xP):
    return -xP+445

x = np.arange(0, 250, 0.1)

plt.plot(x, Ep(x), 'b')
plt.plot(x, Kp(x), 'g')

plt.axis((0,250,0,1000))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('E\'(x) und K\'(x)')
plt.xlabel('x')
plt.xticks(np.arange(0,250,25))

plt.show()