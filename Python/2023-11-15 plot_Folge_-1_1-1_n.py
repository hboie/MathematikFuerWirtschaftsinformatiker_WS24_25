import numpy as np
import matplotlib.pyplot as plt

n = np.linspace(1, 10, 10)

a = (-1)**n*(1-1/(n+1))

plt.plot(n, a, 'o', color='r');

plt.annotate(r'$a_n=(-1)^n\cdot\left(1-\frac{1}{n+1}\right)$', (6.5, 1.3), fontsize=14, color='r')    

plt.axis((0,10.5,-2,2))

plt.axhline(y=0, color='k', linestyle='-')
plt.xticks(np.arange(0,10.1,1))
plt.yticks(np.arange(-2,2.1,1))
plt.grid()

plt.ylabel('$a_n$')
plt.xlabel('$n$')

plt.show()