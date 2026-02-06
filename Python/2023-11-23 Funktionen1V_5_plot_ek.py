import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    if xP < 16:
        return 0
    elif xP < 17:
        return 1100
    elif xP < 18:
        return 1200
    elif xP < 19:
        return 1300
    else:
        return 2750

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.grid()

x1 = np.arange(0, 16, 0.01)
x2 = np.arange(16, 17, 0.01)
x3 = np.arange(17, 18, 0.01)
x4 = np.arange(18, 19, 0.01)
x5 = np.arange(19, 22, 0.01)

plt.plot(x1, [f(xI) for xI in x1], 'b')
plt.plot(x2, [f(xI) for xI in x2], 'b')
plt.plot(x3, [f(xI) for xI in x3], 'b')
plt.plot(x4, [f(xI) for xI in x4], 'b')
plt.plot(x5, [f(xI) for xI in x5], 'b')

plt.axis((0,22,0,2800))


plt.annotate(r'Einkommen eines Azubis', (1,2400), fontsize=14, color='b') 

plt.show()