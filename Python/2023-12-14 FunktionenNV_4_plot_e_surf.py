import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def f(x1P, x2P):
    return 1/(2*np.pi)*np.exp(-(x1P**2+x2P**2)/2)

x1 = np.arange(-5, 5, 0.01)
x2 = np.arange(-5, 5, 0.01)

X1,X2 = np.meshgrid(x1, x2)

F = f(X1, X2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(X1, X2, F, cmap=cm.plasma, antialiased=True)
#surf = ax.plot_surface(X1, X2, F, rstride=50, cstride=50, cmap=cm.plasma, antialiased=True)
#surf = ax.plot_surface(X1, X2, F, rstride=50, cstride=50, cmap=cm.plasma, antialiased=True, alpha=0.7)

fig.colorbar(surf, shrink=0.5, aspect=10)

plt.title(r'$f(x_1,x_2)=\frac{1}{2\pi}e^{-\frac{x_1^2+x_2^2}{2}}$')

plt.show()