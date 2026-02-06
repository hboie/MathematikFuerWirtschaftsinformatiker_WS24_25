import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return xP/np.abs(xP)*1/(pow(np.abs(xP),1/3))

x_1 = np.arange(-3, -0.01, 0.01)
x_2 = np.arange(0.01, 3, 0.01)

fig = plt.figure()
ax = fig.gca()

plt.plot(x_1, f(x_1), 'b')
plt.plot(x_2, f(x_2), 'b')

plt.axis((-3,3,-5,5))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

plt.fill_between(x_2, f(x_2), where=(x_2>0)&(x_2<1), color='g', alpha=.5)

plt.annotate(r'$\frac{1}{\sqrt[3]{x}}$', (1.5,3), fontsize=20, color='b') 

plt.show()