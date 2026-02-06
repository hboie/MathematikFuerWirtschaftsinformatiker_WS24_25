import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

from matplotlib.backend_bases import MouseButton

count = 0

x1 = np.arange(0, 8, 0.01)
x2 = np.arange(-4, 4, 0.01)

def f(x1P, x2P):
    return x1P**2+2*x1P*x2P

def cut(x1P):
    return 4-x1P

xs = np.linspace(0, 8, 100)
ys = cut(xs)
zs = np.linspace(0, 100, 100)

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
    global xs, zs
    X, Z = np.meshgrid(xs, zs)
    ax.plot_surface(X, ys, Z, antialiased=True, alpha=0.5)

    global count
    count += 1
    plt.show()

def plot_cut_func():
    global xs, ys
    ax.plot(xs, ys, f(xs,ys), color='r', linewidth=2)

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

plt.title(r'$f(x_1,x_2)=x_1^2+2x_1x_2$')

plot_func()


