import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def f(x1P, x2P):
    return 39*x1P-3/2*x1P**2+32*x2P-x2P**2+x1P*x2P-250

x1 = np.arange(0, 50, 0.1)
x2 = np.arange(0, 50, 0.1)

X1,X2 = np.meshgrid(x1, x2)

F = f(X1, X2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(X1, X2, F, cmap=cm.plasma, antialiased=True)

fig.colorbar(surf, shrink=0.5, aspect=10)

plt.title(r'$f(x_1,x_2)=39x_1-\frac{3}{2}x_1^2+32x_2-x_2^2+x_1x_2-250$')

plt.show()