import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

v1 = np.array([2,3])
v2 = np.array([1,5])
v3 = v1 - v2
print(v3)
count = 0

def first_plot():
    global ax
    global v1
    global v2
    
    ax.quiver(0, 0, v1[0], v1[1], scale_units ='xy', angles='xy', scale=1, color="b")
    ax.annotate(r'$\vec{x}$', (1,2.5), fontsize=14, color='b')

    ax.quiver(0, 0, v2[0], v2[1], scale_units ='xy', angles='xy', scale=1, color="g")
    ax.annotate(r'$\vec{y}$', (.2,4.8), fontsize=14, color='g')

    global count
    count += 1

def second_plot():
    global ax
    global v1
    global v2

    ax.quiver(v1[0], v1[1], -v2[0], -v2[1], scale_units ='xy', angles='xy', scale=1, color="g")
    ax.annotate(r'$-\vec{y}$', (2,-1), fontsize=14, color='g')

    global count
    count += 1

    plt.show()

def third_plot():
    global ax
    global v3
    
    ax.quiver(0, 0, v3[0], v3[1], scale_units ='xy', angles='xy', scale=1, color="r")
    ax.annotate(r'$\vec{x}-\vec{y}$', (.5,-3), fontsize=14, color='r')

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

ax.set_xlim([-4,6])
ax.set_ylim([-4,6])

ax.set_xlabel("x")
ax.set_ylabel("y")

ax.quiver(-4, 0, 10, 0, scale_units ='xy', scale=1, color='k') # x-axis
ax.quiver(0, -4, 0, 10, scale_units ='xy', scale=1, color='k') # y-axis

first_plot()

plt.connect('button_press_event', on_click)

plt.show()
