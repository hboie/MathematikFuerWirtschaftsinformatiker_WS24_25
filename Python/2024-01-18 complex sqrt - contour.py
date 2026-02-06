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
    y = z**2-1
    return y.real

def i1(x1P, x2P):
    z = x1P+1j*x2P
    y = z**2-1
    return y.imag

def r2(x1P, x2P):
    z = x1P+1j*x2P
    y = z**2+1
    return y.real

def i2(x1P, x2P):
    z = x1P+1j*x2P
    y = z**2+1
    return y.imag

def r3(x1P, x2P):
    z = x1P+1j*x2P
    y = z**3+1
    return y.real

def i3(x1P, x2P):
    z = x1P+1j*x2P
    y = z**3+1
    return y.imag

def r4(x1P, x2P):
    z = x1P+1j*x2P
    y = z**4+1
    return y.real

def i4(x1P, x2P):
    z = x1P+1j*x2P
    y = z**4+1
    return y.imag

def r5(x1P, x2P):
    z = x1P+1j*x2P
    y = z**5+1
    return y.real

def i5(x1P, x2P):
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

R5 = r5(X1, X2)
I5 = i5(X1, X2)

levels = np.linspace(0, 0, 1)

def plot(R,I,tstr):
    ax = fig.gca()
    ax.set_aspect("equal", adjustable="box")
    
    cset = plt.contour(X1, X2, R, levels=levels, colors='b')
    plt.clabel(cset, inline=True, fmt='Re %d', fontsize=10)

    cset = plt.contour(X1, X2, I, levels=levels, colors='g')
    plt.clabel(cset, inline=True, fmt='Im %d', fontsize=10)

    plt.xlabel('Re(z)')
    plt.ylabel('Im(z)')

    plt.title(tstr)

    global count
    count += 1

    plt.show()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            plt.clf()
            plot(R2,I2,r'$z^2+1$')
        elif count == 2:
            plt.clf()
            plot(R3,I3,r'$z^3+1$')
        elif count == 3:
            plt.clf()
            plot(R4,I4,r'$z^4+1$')
        elif count == 4:
            plt.clf()
            plot(R5,I5,r'$z^5+1$')
            
fig = plt.figure()

plt.connect('button_press_event', on_click)

plot(R1,I1,r'$z^2-1$')
