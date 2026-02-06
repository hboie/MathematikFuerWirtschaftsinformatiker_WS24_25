import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def f(x1P, x2P):
    return -2*x1P**2+2*x1P*x2P-3*x2P**2+22*x1P-26*x2P+576

x1 = np.arange(-20, 20, 0.01)
x2 = np.arange(-20, 20, 0.01)

X1,X2 = np.meshgrid(x1, x2)

F = f(X1, X2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(X1, X2, F, cmap=cm.plasma, antialiased=True)

fig.colorbar(surf, shrink=0.5, aspect=10)

plt.title(r'$f(x_1,x_2)=-2x_1^2+2x_1\cdot x_2-3x_2^2+22x_1-26x_2+576$')

plt.show()