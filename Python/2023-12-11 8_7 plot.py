import numpy as np
import matplotlib.pyplot as plt

def K(xP):
    return Kf(xP) + Kv(xP)*xP

def Kf(xP):
    return 550

def Kv(xP):
    return 85-0.3*x

def p(xP):
    return 145-0.8*x

def E(xP):
    return p(xP)*x

def G(xP):
    return E(xP)-K(xP)

x = np.arange(0, 100, 0.01)

fig = plt.figure()

plt.plot(x, K(x), 'g')
plt.plot(x, E(x), 'b')
plt.plot(x, G(x), 'r')

plt.axis((0,100,0,10000))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('E, K, G')
plt.xlabel('x')
plt.xticks(np.arange(0,100.1,10))
plt.yticks(np.arange(0,10000.1,500))
plt.grid()

plt.annotate(r'$E(x)=-0.8x^2+145x$', (10,9000), fontsize=16, color='b')    
plt.annotate(r'$K(x)=-0.3x^2+85x+550$', (10,8000), fontsize=16, color='g')    
plt.annotate(r'$G(x)=-0.5x^2+60x-550$', (10,7000), fontsize=16, color='r')    


plt.show()