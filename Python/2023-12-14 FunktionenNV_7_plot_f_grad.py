import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

def f(x1P, x2P):
    return (x1P**2+x2P**2-20)**2/400

def f1(x1P, x2P):
    return x1P*(x1P**2+x2P**2-20)/100

def f2(x1P, x2P):
    return x2P*(x1P**2+x2P**2-20)/100

x1 = np.arange(-4.7, 4.7, 0.01)
x2 = np.arange(-4.7, 4.7, 0.01)

X1,X2 = np.meshgrid(x1, x2)

F = f(X1, X2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(X1, X2, F, cmap=cm.plasma, antialiased=True, alpha=0.5)

fig.colorbar(surf, shrink=0.5, aspect=10)

P1x=1
P1y=2

gradP1 = [f1(P1x,P1y), f2(P1x,P1y), 0]
P1 = [P1x, P1y, f(P1x,P1y)]

ax.quiver(P1[0], P1[1], P1[2], gradP1[0], gradP1[1], gradP1[2], color='r', arrow_length_ratio=0.2)

plt.title(r'$f(x_1,x_2)=\frac{1}{400}(x_1^2+x_2^2-20)^2$')

plt.show()