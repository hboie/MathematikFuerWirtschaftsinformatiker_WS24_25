import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def f(x1P, x2P):
    return x1P**2+x2P**2

x1 = np.arange(-5, 5, 0.01)
x2 = np.arange(-5, 5, 0.01)

X1,X2 = np.meshgrid(x1, x2)

F = f(X1, X2)

im = plt.imshow(F, cmap=cm.plasma) 

cset = plt.contour(F, np.arange(0, 50, 5), linewidths=2, cmap=cm.Set2)
plt.clabel(cset, inline=True, fmt='%d', fontsize=10)

plt.colorbar(im)

plt.title(r'$f(x_1,x_2)=x_1^2+x_2^2$')

plt.show()