import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

v1 = [1,2,0]
v2 = [2,1,0]
v3 = [3,3,0]
v4 = [4,5,0]
v5 = [-2,-3,0]
v6 = [-1,-3,0]
v7 = [0.5,0.5,2]

count = 0

def plot_vec(v,c):
    global ax
    ax.quiver(0, 0, 0, v[0], v[1], v[2], color=c, arrow_length_ratio=0.1)
    
    global count
    count += 1
    
    plt.show()
    
def plot_plane():
    global ax
    x = np.arange(-5, 5.1, 1)
    y = np.arange(-5, 5.1, 1)
    xx, yy = np.meshgrid(x, y, sparse=True)
    z = 0*xx + 0*yy

    ax.plot_surface(xx, yy, z, alpha=0.5)

    global count
    count += 1
    
    plt.show()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            plot_vec(v2,"g")
        elif count == 2:
            plot_vec(v3,"b")
        elif count == 3:
            plot_vec(v4,"m")
        elif count == 4:
            plot_plane()
        elif count == 5:
            plot_vec(v5,"c")
        elif count == 6:
            plot_vec(v6,"brown")
        elif count > 6:
            plt.clf()
            create_subplot()
            plot_vec(v1,"r")
            plot_vec(v2,"g")
            plot_vec(v7,"b")

def create_subplot():
    global ax
    ax = fig.add_subplot(111, projection='3d')

    ax.set_xlim([-5,5])
    ax.set_ylim([-5,5])
    ax.set_zlim([-5,5])

    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.set_zlabel("x3")

    ax.quiver(-5, 0, 0, 10, 0, 0, color='k', arrow_length_ratio=0.1) # x-axis
    ax.quiver(0, -5, 0, 0, 10, 0, color='k', arrow_length_ratio=0.1) # y-axis
    ax.quiver(0, 0, -5, 0, 0, 10, color='k', arrow_length_ratio=0.1) # z-axis

fig = plt.figure()

fig.canvas.mpl_connect('button_press_event', on_click)

create_subplot()

plot_vec(v1,"r")