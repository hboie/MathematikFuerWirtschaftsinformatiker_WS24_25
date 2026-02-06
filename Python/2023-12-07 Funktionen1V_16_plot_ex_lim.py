import numpy as np
import matplotlib.pyplot as plt
from math import factorial

from matplotlib.backend_bases import MouseButton

count = 0

def e(xP):
    return np.exp(xP)

def lim1(xP):
    return 1+xP

def lim2(xP):
    return lim1(xP)+xP**2/factorial(2)

def lim3(xP):
    return lim2(xP)+xP**3/factorial(3)

def lim4(xP):
    return lim3(xP)+xP**4/factorial(4)

def lim5(xP):
    return lim4(xP)+xP**5/factorial(5)

def lim6(xP):
    return lim5(xP)+xP**6/factorial(6)

def plot1():
    plt.plot(x, lim1(x), 'b')
    plt.plot(x, e(x), 'r')

    plt.annotate(r'$e^x$', (1,8), fontsize=14, color='r')    
    plt.annotate(r'$1+x$', (1,1), fontsize=14, color='b')    

    global count
    count += 1

    plt.show()

def plot2():
    plt.plot(x, lim2(x), 'b')
    plt.plot(x, e(x), 'r')

    plt.annotate(r'$e^x$', (1,8), fontsize=14, color='r')    
    plt.annotate(r'$1+x+\frac{x^2}{2!}$', (1,1), fontsize=14, color='b')    

    global count
    count += 1

    plt.show()

def plot3():
    plt.plot(x, lim3(x), 'b')
    plt.plot(x, e(x), 'r')

    plt.annotate(r'$e^x$', (1,8), fontsize=14, color='r')    
    plt.annotate(r'$1+x+\frac{x^2}{2!}+\frac{x^3}{3!}$', (1,1), fontsize=14, color='b')    

    global count
    count += 1

    plt.show()

def plot4():
    plt.plot(x, lim4(x), 'b')
    plt.plot(x, e(x), 'r')

    plt.annotate(r'$e^x$', (1,8), fontsize=14, color='r')    
    plt.annotate(r'$1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}$', (1,1), fontsize=14, color='b')    

    global count
    count += 1

    plt.show()

def plot5():
    plt.plot(x, lim5(x), 'b')
    plt.plot(x, e(x), 'r')

    plt.annotate(r'$e^x$', (1,8), fontsize=14, color='r')    
    plt.annotate(r'$1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}+\frac{x^5}{5!}$', (1,1), fontsize=14, color='b')    

    global count
    count += 1

    plt.show()

def plot6():
    plt.plot(x, lim6(x), 'b')
    plt.plot(x, e(x), 'r')

    plt.annotate(r'$e^x$', (1,8), fontsize=14, color='r')    
    plt.annotate(r'$1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}+\frac{x^5}{5!}+\frac{x^6}{6!}$', (1,1), fontsize=14, color='b')    

    global count
    count += 1

    plt.show()

def clear_plot():
    plt.clf()

    plt.axis((-2,6,0,10))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.axvline(x=0, color='k', linestyle='-')
    plt.ylabel('y')
    plt.xlabel('x')
    plt.xticks(np.arange(-1,5.1,2))
    plt.yticks(np.arange(0,9.1,2))
    plt.grid()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            clear_plot()
            plot2()
        elif count == 2:
            clear_plot()
            plot3()
        elif count == 3:
            clear_plot()
            plot4()
        elif count == 4:
            clear_plot()
            plot5()
        elif count == 5:
            clear_plot()
            plot6()

x = np.arange(-2, 6, 0.01)

fig = plt.figure()
ax = fig.gca()

ax.set_aspect("equal", adjustable="box")

plt.connect('button_press_event', on_click)

clear_plot()
plot1()