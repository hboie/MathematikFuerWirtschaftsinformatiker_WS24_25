import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

x = np.arange(-10, 10, 0.01)

def f(xP):
    return 2*xP+2

def g(xP):
    return 0.5*xP-1

def first_plot():
    plt.plot(x, f(x), 'b')

    plt.axis((-10,10,-10,10))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.axvline(x=0, color='k', linestyle='-')
    plt.ylabel('f(x)')
    plt.xlabel('x')
    plt.grid()
    
    plt.annotate(r'$2x+2$', (0.5,8), fontsize=14, color='b')

    plt.show()
    
def second_plot():
    plt.plot(x, g(x), 'r')

    plt.annotate(r'$\frac{1}{2}x-1$', (6,3.5), fontsize=14, color='r')

    plt.show()

def on_click(event):
    if event.button is MouseButton.LEFT:
        second_plot()
        
plt.connect('button_press_event', on_click)

first_plot()
