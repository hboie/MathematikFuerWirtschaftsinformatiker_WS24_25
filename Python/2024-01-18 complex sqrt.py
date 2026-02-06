import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

from matplotlib.backend_bases import MouseButton

count = 0

min_x1 = -2
max_x1 = 2
min_x2 = -2
max_x2 = 2

def r(x1P, x2P):
    z = x1P+1j*x2P
    y = z**2+1
    return y.real

def i(x1P, x2P):
    z = x1P+1j*x2P
    y = z**2+1
    return y.imag

x1 = np.arange(min_x1, max_x1, 0.01)
x2 = np.arange(min_x2, max_x2, 0.01)

X1,X2 = np.meshgrid(x1, x2)

R = r(X1, X2)
I = i(X1, X2)
Z = 0*X1 + 0*X2

max_z1 = r(max_x1,0)
min_z1 = r(0, min_x2)
max_z2 = i(max_x1, max_x2)
min_z2 = i(max_x1, min_x2)

z1s = np.linspace(min_z1, max_z1, 100)
z2s = np.linspace(min_z2, max_z2, 100)
x1s = np.linspace(min_x1, max_x1, 100)
y1s = np.linspace(0, 0, 100)
x2s = np.linspace(0, 0, 100)
y2s = np.linspace(min_x2, max_x2, 100)

def plot_func(al,cb):
    surf1 = sub1.plot_surface(X1, X2, R, cmap=cm.plasma, antialiased=True, alpha=al)
    if cb == 1:
        fig.colorbar(surf1, shrink=0.5, aspect=10)
    sub1.set_title(r'$Re(z^2+1)$')

    surf2 = sub2.plot_surface(X1, X2, I, cmap=cm.plasma, antialiased=True, alpha=al)
    if cb == 1:
        fig.colorbar(surf2, shrink=0.5, aspect=10)

    sub2.set_title(r'$Im(z^2+1)$')

def plot_real_plane():
    X1, Z1 = np.meshgrid(x1, z1s)
    X2, Z2 = np.meshgrid(x1, z2s)
    Y = 0
    sub1.plot_surface(X1, Y, Z1, antialiased=True, alpha=0.5)
    sub2.plot_surface(X2, Y, Z2, antialiased=True, alpha=0.5)

    sub1.plot(x1s, y1s, r(x1s,y1s), color='r', linewidth=2)
    sub2.plot(x1s, y1s, i(x1s,y1s), color='r', linewidth=2)

    global count
    count += 1

    plt.show()

def plot_imag_plane():
    Y1, Z1 = np.meshgrid(x2, z1s)
    Y2, Z2 = np.meshgrid(x2, z2s)
    X = 0
    sub1.plot_surface(X, Y1, Z1, antialiased=True, alpha=0.5)
    sub2.plot_surface(X, Y2, Z2, antialiased=True, alpha=0.5)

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