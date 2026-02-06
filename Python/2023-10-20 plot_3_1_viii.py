import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

count = 0

x_n = np.arange(-5, 1.99, 0.01)
x_p = np.arange(2.01, 7, 0.01)

def f(xP):
    return (xP-1)/(2*xP-4)

def g(xP):
    return (2*xP+2)/(xP-2)

def first_plot():
    global x_n
    global x_p

    plt.plot(x_n, f(x_n), 'b')
    plt.plot(x_p, f(x_p), 'b')

    plt.plot(x_n, g(x_n), 'g')
    plt.plot(x_p, g(x_p), 'g')

    plt.axis((-5,7,-20,20))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.axvline(x=0, color='k', linestyle='-')
    plt.ylabel('f(x)')
    plt.xlabel('x')
    plt.grid()

    global count
    count += 1

    plt.show()

def second_plot():
    global x_n
    global x_p

    plt.plot(x_n, f(x_n)-g(x_n), 'r')
    plt.plot(x_p, f(x_p)-g(x_p), 'r')

    plt.axis((-5,7,-20,20))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.axvline(x=0, color='k', linestyle='-')
    plt.ylabel('f(x)')
    plt.xlabel('x')
    plt.grid()

    global count
    count += 1

    plt.show()

def on_click(event):
    if event.button is MouseButton.LEFT:
        global count
        if count == 1:
            plt.clf()
            second_plot()

plt.connect('button_press_event', on_click)

first_plot()
