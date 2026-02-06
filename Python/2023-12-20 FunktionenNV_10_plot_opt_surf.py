import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def c1(x1P):
    return 1/8*x1P**2-4*x1P+500

def c2(x2P):
    return 1/4*x2P**2-7/2*x2P+600

def c(x1P, x2P):
    return c1(x1P)+c2(x2P)

x1 = np.arange(0, 80, 0.2)
x2 = np.arange(0, 80, 0.2)

X1,X2 = np.meshgrid(x1, x2)

F = c(X1, X2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(X1, X2, F, cmap=cm.plasma, antialiased=True)

fig.colorbar(surf, shrink=0.5, aspect=10)

plt.title(r'$c(x_1,x_2)=\frac{1}{8}x_1^2-4x_1+\frac{1}{4}x_2^2-\frac{7}{2}x_2$')

plt.show()