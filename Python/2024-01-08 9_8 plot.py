import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

from matplotlib.backend_bases import MouseButton

count = 0

x1 = np.arange(-6, 6, 0.01)
x2 = np.arange(-6, 6, 0.01)

def f(x1P, x2P):
    return 1/3*x1P**3+x1P*x2P-x2P-3*x1P

def cut(x1P):
    return x1P**2/(1-x1P)

xs1 = np.arange(-6, 0.85, 0.01)
xs2 = np.arange(1.25, 5, 0.01)
ys1 = cut(xs1)
ys2 = cut(xs2)
zs = np.linspace(-75, 50, 50)

def plot_func():
    global x1, x2
    X1,X2 = np.meshgrid(x1, x2)
    F = f(X1, X2)
    surf = ax.plot_surface(X1, X2, F, cmap=cm.plasma, antialiased=True, alpha=0.5)
    fig.colorbar(surf, shrink=0.5, aspect=10)

    global count
    count += 1
    plt.show()
    
def plot_cut():
    global xs1, xs2, zs
    X1, Z1 = np.meshgrid(xs1, zs)
    ax.plot_surface(X1, ys1, Z1, antialiased=True, alpha=0.5)

    X2, Z2 = np.meshgrid(xs2, zs)
    ax.plot_surface(X2, ys2, Z2, antialiased=True, color='tab:blue', alpha=0.5)

    global count
    count += 1
    plt.show()

def plot_cut_func():
    global xs1, ys1, xs2, ys2
    ax.plot(xs1, ys1, f(xs1,ys1), color='r', linewidth=2)
    ax.plot(xs2, ys2, f(xs2,ys2), color='r', linewidth=2)

    global count
    count += 1
    plt.show()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            plot_cut()
        elif count == 2:
            plot_cut_func()
        
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

plt.connect('button_press_event', on_click)

plt.title(r'$f(x_1,x_2)=\frac{1}{3}x_1^3+x_1x_2-3x_1-x_2$')

plot_func()


