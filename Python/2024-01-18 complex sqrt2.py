import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm

from matplotlib.backend_bases import MouseButton

count = 0

min_x1 = -2
max_x1 = 2
min_x2 = -2
max_x2 = 2

def r1(x1P, x2P):
    z = x1P+1j*x2P
    y = z**2+1
    return y.real

def i1(x1P, x2P):
    z = x1P+1j*x2P
    y = z**2+1
    return y.imag

def r2(x1P, x2P):
    z = x1P+1j*x2P
    y = z**3+1
    return y.real

def i2(x1P, x2P):
    z = x1P+1j*x2P
    y = z**3+1
    return y.imag

def r3(x1P, x2P):
    z = x1P+1j*x2P
    y = z**4+1
    return y.real

def i3(x1P, x2P):
    z = x1P+1j*x2P
    y = z**4+1
    return y.imag

def r4(x1P, x2P):
    z = x1P+1j*x2P
    y = z**5+1
    return y.real

def i4(x1P, x2P):
    z = x1P+1j*x2P
    y = z**5+1
    return y.imag

x1 = np.arange(min_x1, max_x1, 0.01)
x2 = np.arange(min_x2, max_x2, 0.01)

X1,X2 = np.meshgrid(x1, x2)

R1 = r1(X1, X2)
I1 = i1(X1, X2)

R2 = r2(X1, X2)
I2 = i2(X1, X2)

R3 = r3(X1, X2)
I3 = i3(X1, X2)

R4 = r4(X1, X2)
I4 = i4(X1, X2)

def plot_func(R,I,Rstr,Istr,cb):
    surf1 = sub1.plot_surface(X1, X2, R, cmap=cm.plasma, antialiased=True)
    if cb == 1:
        fig.colorbar(surf1, shrink=0.5, aspect=10)
    sub1.set_title(Rstr)

    surf2 = sub2.plot_surface(X1, X2, I, cmap=cm.plasma, antialiased=True)
    if cb == 1:
        fig.colorbar(surf2, shrink=0.5, aspect=10)

    sub2.set_title(Istr)

    global count
    count += 1

    plt.show()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            sub1.cla()
            sub2.cla()
            plot_func(R2,I2,r'$Re(z^3+1)$',r'$Im(z^3+1)$',0)
        elif count == 2:
            sub1.cla()
            sub2.cla()
            plot_func(R3,I3,r'$Re(z^4+1)$',r'$Im(z^4+1)$',0)
        elif count == 3:
            sub1.cla()
            sub2.cla()
            plot_func(R4,I4,r'$Re(z^5+1)$',r'$Im(z^5+1)$',0)

fig = plt.figure(figsize=(7,5))

plt.connect('button_press_event', on_click)

sub1 = fig.add_subplot(121, projection='3d')

sub2 = fig.add_subplot(122, projection='3d')

plot_func(R1,I1,r'$Re(z^2+1)$',r'$Im(z^2+1)$',1)
