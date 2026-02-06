import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

v1 = [4,0,0]
v2 = [2,1,0]
v3 = [-3,0,1]

count = 0

def plot_vec():
    global ax
    ax.quiver(0, 0, 0, v1[0], v1[1], v1[2], color="r", linewidths=2, arrow_length_ratio=0.3)
    ax.quiver(v1[0], v1[1], v1[2], v2[0], v2[1], v2[2], linewidths=2, color="g", arrow_length_ratio=0.3)
    ax.quiver(v1[0], v1[1], v1[2], v3[0], v3[1], v3[2], linewidths=2, color="b", arrow_length_ratio=0.3)
    
    global count
    count += 1
    
    plt.show()
    
def plot_plane():
    global ax
    x = np.arange(-10, 10.1, 1)
    y = np.arange(-10, 10.1, 1)
    xx, yy = np.meshgrid(x, y, sparse=True)
    z = 4/3 - 1/3*xx + 2/3*yy

    ax.plot_surface(xx, yy, z, alpha=0.5)

    global count
    count += 1
    
    plt.show()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            plot_plane()

def create_subplot():
    global ax
    ax = fig.add_subplot(111, projection='3d')

    ax.set_xlim([-10,10])
    ax.set_ylim([-10,10])
    ax.set_zlim([-10,10])

    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.set_zlabel("x3")

    ax.quiver(-10, 0, 0, 20, 0, 0, color='k', linewidths=0.5, arrow_length_ratio=0.05) # x-axis
    ax.quiver(0, -10, 0, 0, 20, 0, color='k', linewidths=0.5, arrow_length_ratio=0.05) # y-axis
    ax.quiver(0, 0, -10, 0, 0, 20, color='k', linewidths=0.5, arrow_length_ratio=0.05) # z-axis

fig = plt.figure()

fig.canvas.mpl_connect('button_press_event', on_click)

create_subplot()

plot_vec()