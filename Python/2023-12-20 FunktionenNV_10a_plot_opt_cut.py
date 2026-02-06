import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

from matplotlib.backend_bases import MouseButton

count = 0

x1 = np.arange(0, 80, 0.1)
x2 = np.arange(0, 80, 0.1)

def c1(x1P):
    return 1/8*x1P**2-4*x1P+500

def c2(x2P):
    return 1/4*x2P**2-7/2*x2P+600

def c(x1P, x2P):
    return c1(x1P)+c2(x2P)

def cut(x1P):
    return 80-x1P

xs = np.linspace(0, 80, 100)
ys = cut(xs)
zs = np.linspace(1200, 2750, 100)

def plot_func():
    global x1, x2
    X1,X2 = np.meshgrid(x1, x2)
    F = c(X1, X2)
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
    ax.plot(xs, ys, c(xs,ys), color='r', linewidth=2)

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

plt.title(r'$c(x_1,x_2)=\frac{1}{8}x_1^2-4x_1+\frac{1}{4}x_2^2-\frac{7}{2}x_2$')

plot_func()


