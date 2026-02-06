import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return 3-xP**3+200*xP**2

x = np.arange(-500, 500, 0.1)

plt.plot(x, f(x), 'b')

plt.axis((-300,300,-2000000,2000000))

plt.axhline(y=0, color='k', linestyle='-')
plt.axvline(x=0, color='k', linestyle='-')
plt.ylabel('f(x)')
plt.xlabel('x')
plt.xticks(np.arange(-200,200.1,100))
plt.yticks(np.arange(-2000000,2000000.1,1000000))
plt.grid()

plt.annotate(r'$3-x^3+200x^2$', (-280,-1500000), fontsize=16, color='b')    

plt.show()