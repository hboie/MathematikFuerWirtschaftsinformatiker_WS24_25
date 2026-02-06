import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

from matplotlib.backend_bases import MouseButton

count = 0

min_x1 = -1
max_x1 = 1
min_x2 = -6.28
max_x2 = 6.28

def r(x1P, x2P):
    z = x1P+1j*x2P
    y = np.exp(z)
    return y.real

def i(x1P, x2P):
    z = x1P+1j*x2P
    y = np.exp(z)
    return y.imag

x1 = np.arange(min_x1, max_x1, 0.01)
x2 = np.arange(min_x2, max_x2, 0.01)

X1,X2 = np.meshgrid(x1, x2)

R = r(X1, X2)
I = i(X1, X2)
Z = 0*X1 + 0*X2

max_z = np.exp(max_x1)
min_z = -max_z

zs = np.linspace(min_z, max_z, 100)
x1s = np.linspace(min_x1, max_x1, 100)
y1s = np.linspace(0, 0, 100)
x2s = np.linspace(0, 0, 100)
y2s = np.linspace(min_x2, max_x2, 100)

def plot_func(al,cb):
    surf1 = sub1.plot_surface(X1, X2, R, cmap=cm.plasma, antialiased=True, alpha=al)
    if cb == 1:
        fig.colorbar(surf1, shrink=0.5, aspect=10)
    sub1.set_title(r'$Re(e^z)$')

    surf2 = sub2.plot_surface(X1, X2, I, cmap=cm.plasma, antialiased=True, alpha=al)
    if cb == 1:
        fig.colorbar(surf2, shrink=0.5, aspect=10)

    sub2.set_title(r'$Im(e^z)$')

def plot_real_plane():
    X, Z = np.meshgrid(x1, zs)
    Y = 0
    sub1.plot_surface(X, Y, Z, antialiased=True, alpha=0.5)
    sub2.plot_surface(X, Y, Z, antialiased=True, alpha=0.5)

    sub1.plot(x1s, y1s, r(x1s,y1s), color='r', linewidth=2)
    sub2.plot(x1s, y1s, i(x1s,y1s), color='r', linewidth=2)

    global count
    count += 1

    plt.show()

def plot_imag_plane():
    Y, Z = np.meshgrid(x2, zs)
    X = 0
    sub1.plot_surface(X, Y, Z, antialiased=True, alpha=0.5)
    sub2.plot_surface(X, Y, Z, antialiased=True, alpha=0.5)

    sub1.plot(x2s, y2s, r(x2s,y2s), color='r', linewidth=2)
    sub2.plot(x2s, y2s, i(x2s,y2s), color='r', linewidth=2)

    global count
    count += 1

    plt.show()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 0:
            sub1.cla()
            sub2.cla()
            plot_func(0.6,0)
            plot_real_plane()
        elif count == 1:
            sub1.cla()
            sub2.cla()
            plot_func(0.6,0)
            plot_imag_plane()

fig = plt.figure(figsize=(7,5))

plt.connect('button_press_event', on_click)

sub1 = fig.add_subplot(121, projection='3d')
sub2 = fig.add_subplot(122, projection='3d')

plot_func(1,1)

plt.show()