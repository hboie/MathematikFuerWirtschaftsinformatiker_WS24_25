import numpy as np
import matplotlib.pyplot as plt

def C(xP):
    return 22+25*xP-0.25*xP**2+0.002*xP**3

x = np.arange(0, 100, 0.01)

fig = plt.figure()

plt.plot(x, C(x), 'g')

plt.axis((0,100,0,3000))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('C(x)')
plt.xlabel('x')
plt.xticks(np.arange(0,100.1,10))
plt.yticks(np.arange(0,3000.1,500))
plt.grid()

plt.annotate(r'$C(x)=22+25x-\frac{1}{4}x^2+\frac{1}{500}x^3$', (30,250), fontsize=16, color='g') 

plt.show()