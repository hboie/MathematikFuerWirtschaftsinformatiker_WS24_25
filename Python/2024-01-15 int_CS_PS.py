import numpy as np
import matplotlib.pyplot as plt

def f(qP):
    return 393-1.2*qP+0.001*qP**2

def g(qP):
    return 0.2*qP+0.001*qP**2+15

def pp(qP):
    return 141.9

x = np.arange(0, 500, 1)

fig = plt.figure()
ax = fig.gca()

plt.plot(x, f(x), 'g')
plt.plot(x, g(x), 'm')

plt.axis((0,500,0,500))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('Preis')
plt.xlabel('Menge')
plt.grid()

plt.fill_between(x, pp(x), f(x), where=(0<x)&(x<270), color='g', alpha=.3)
plt.fill_between(x, g(x), pp(x), where=(0<x)&(x<270), color='m', alpha=.3)

plt.annotate(r'$Nachfrage$', (390,20), fontsize=12, color='g') 
plt.annotate(r'$Angebot$', (410,230), fontsize=12, color='m') 

plt.annotate(r'$Kosumentenrente$', (10,170), fontsize=12, color='g') 
plt.annotate(r'$Produzentenrente$', (10,100), fontsize=12, color='m') 

plt.show()