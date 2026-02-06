import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def f(x1P, x2P):
    return x1P**2+3*x2P**2-x1P*x2P-7*x1P-2*x2P+3

x1 = np.arange(-5, 15, 0.02)
x2 = np.arange(-5, 10, 0.02)

X1,X2 = np.meshgrid(x1, x2)

F = f(X1, X2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(X1, X2, F, cmap=cm.plasma, antialiased=True)

fig.colorbar(surf, shrink=0.5, aspect=10)

plt.title(r'$f(x_1,x_2)=x_1^2+3x_2^2-x_1x_2-7x_1-2x_2+3$')

plt.show()