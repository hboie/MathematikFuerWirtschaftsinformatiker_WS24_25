import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

xa = np.array([3,1])
xb = np.array([-2,3])

A = np.matrix([[0.5*np.sqrt(3), -0.5], [0.5, 0.5*np.sqrt(3)]])

print("xa:\n", xa, "\n")
print("xb:\n", xb, "\n")

ya = np.squeeze(np.asarray(np.dot(A, xa)))
yb = np.squeeze(np.asarray(np.dot(A, xb)))

print("ya:\n", ya, "\n")
print("yb:\n", yb, "\n")

za = np.squeeze(np.asarray(np.dot(A, ya)))
zb = np.squeeze(np.asarray(np.dot(A, yb)))

print("za:\n", za, "\n")
print("zb:\n", zb, "\n")

count = 0

def first_plot():
    global ax
    global xa
    global xb
    
    ax.quiver(0, 0, xa[0], xa[1], scale_units ='xy', angles='xy', scale=1, color="b")
    ax.annotate(r'$\vec{x}_a$', (3.3,1), fontsize=14, color='b')

    ax.quiver(0, 0, xb[0], xb[1], scale_units ='xy', angles='xy', scale=1, color="g")
    ax.annotate(r'$\vec{x}_b$', (-2.5,3.4), fontsize=14, color='g')

    global count
    count += 1

    plt.show()

def second_plot():
    global ax
    global ya
    global yb
    
    ax.quiver(0, 0, ya[0], ya[1], scale_units ='xy', angles='xy', scale=1, color="b")
    ax.annotate(r'$\vec{y}_a$', (2.2,2.6), fontsize=14, color='b')

    ax.quiver(0, 0, yb[0], yb[1], scale_units ='xy', angles='xy', scale=1, color="g")
    ax.annotate(r'$\vec{y}_b$', (-3.9,1.8), fontsize=14, color='g')

    global count
    count += 1

    plt.show()

def third_plot():
    global ax
    global za
    global zb
    
    ax.quiver(0, 0, za[0], za[1], scale_units ='xy', angles='xy', scale=1, color="b")
    ax.annotate(r'$\vec{z}_a$', (0.6,3.3), fontsize=14, color='b')

    ax.quiver(0, 0, zb[0], zb[1], scale_units ='xy', angles='xy', scale=1, color="g")
    ax.annotate(r'$\vec{z}_b$', (-4.2,-0.6), fontsize=14, color='g')

    global count
    count += 1

    plt.show()

def on_click(event):
    if event.button is MouseButton.LEFT:
        global count
        if count == 1:
            second_plot()
        elif count == 2:
            third_plot()

fig = plt.figure()
ax = fig.gca()

plt.connect('button_press_event', on_click)

ax.set_xlim([-5,5])
ax.set_ylim([-5,5])

ax.set_xlabel("x")
ax.set_ylabel("y")

ax.set_aspect("equal", adjustable="box")

ax.quiver(-5, 0, 10, 0, scale_units ='xy', scale=1, color='k') # x-axis
ax.quiver(0, -5, 0, 10, scale_units ='xy', scale=1, color='k') # y-axis

first_plot()