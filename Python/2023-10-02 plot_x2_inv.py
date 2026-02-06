import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

count = 0

def f(xP):
    return xP**2

def g(xP):
    return np.sqrt(xP)

def first_plot():
    x = np.arange(-10, 10, 0.01)

    plt.plot(x, f(x), 'b')

    plt.axis((-4,10,0,10))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.axvline(x=0, color='k', linestyle='-')
    plt.ylabel('f(x)')
    plt.xlabel('x')
    plt.grid()
    
    plt.annotate(r'$x^2$', (1,8), fontsize=16, color='b')    
    
    global count
    count += 1

    plt.show()

def second_plot():
    x_red = np.arange(0, 10, 0.01)

    plt.plot(x_red, f(x_red), 'b')

    plt.axis((-4,10,0,10))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.axvline(x=0, color='k', linestyle='-')
    plt.ylabel('f(x)')
    plt.xlabel('x')
    plt.grid()
    
    plt.annotate(r'$x^2$', (1,8), fontsize=16, color='b')    
    plt.annotate(r'$x \in \mathbb{R}^+$', (7.5, .5), fontsize=16, color='k')    
    plt.annotate(r'$y \in \mathbb{R}^+$', (-1, 7.5), fontsize=16, color='k', rotation=90)
    
    global count
    count += 1

    plt.show()

def third_plot():
    x_red = np.arange(0, 10, 0.01)

    plt.plot(x_red, g(x_red), 'r')

    global count
    count += 1

    plt.annotate(r'$\sqrt{x}$', (6.5,3), fontsize=16, color='r')    

    plt.show()

def on_click(event):
    if event.button is MouseButton.LEFT:
        global count
        if count == 1:
            plt.clf()
            second_plot()
        elif count == 2:
            third_plot()
        
plt.connect('button_press_event', on_click)

first_plot()