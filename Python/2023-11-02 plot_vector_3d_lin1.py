import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

v1 = [0.5,1,1.5]
v2 = [1,2,3]
v3 = [-0.5,-1,-1.5]
v4 = [-1,-2,-3]

count = 0

def plot_vec(v,c):
    global ax
    ax.quiver(0, 0, 0, v[0], v[1], v[2], color=c, arrow_length_ratio=0.1)
    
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

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

fig.canvas.mpl_connect('button_press_event', on_click)

ax.set_xlim([-3,3])
ax.set_ylim([-3,3])
ax.set_zlim([-3,3])

ax.set_xlabel("x1")
ax.set_ylabel("x2")
ax.set_zlabel("x3")

ax.quiver(-3, 0, 0, 6, 0, 0, color='k', arrow_length_ratio=0.1) # x-axis
ax.quiver(0, -3, 0, 0, 6, 0, color='k', arrow_length_ratio=0.1) # y-axis
ax.quiver(0, 0, -3, 0, 0, 6, color='k', arrow_length_ratio=0.1) # z-axis

plot_vec(v1,"r")