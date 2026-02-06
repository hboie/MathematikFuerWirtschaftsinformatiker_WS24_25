import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

count = 0

x = np.arange(0, 156, 0.1)

f_title = r'$x_1+x_2=156$'
g_title = r'$5x_1+12x_2=1362$'
h_title = r'$240x_1+420x_2=50400$'

def f(xP):
    return 156-xP

def g(xP):
    return (1362-5*xP)/12

def h(xP):
    return (50400-240*xP)/420

def k(xP, g):
    return (g*10000-1250*xP)/1620

def e(x1P, x2P):
    return 1250*x1P+1620*x2P

def first_plot():
    global x
    ax = fig.gca()
    ax.set_aspect("equal", adjustable="box")

    plt.plot(x, f(x), 'b')
    plt.fill_between(x, f(x), where=(0<x)&(x<156), color='b', alpha=.1)

    plt.annotate(f_title, (90,130), fontsize=12, color='b') 

    global count
    count += 1

    plt.show()

def second_plot():
    global x
    ax = fig.gca()
    ax.set_aspect("equal", adjustable="box")

    plt.plot(x, g(x), 'g')
    plt.fill_between(x, g(x), where=(0<x)&(x<156), color='g', alpha=.1)

    plt.annotate(g_title, (90,110), fontsize=12, color='g') 

    global count
    count += 1

    plt.show()

def third_plot():
    global x
    ax = fig.gca()
    ax.set_aspect("equal", adjustable="box")

    plt.plot(x, h(x), 'm')
    plt.fill_between(x, h(x), where=(0<x)&(x<156), color='m', alpha=.1)

    plt.annotate(h_title, (90,90), fontsize=12, color='m') 

    global count
    count += 1

    plt.show()

def plot_edges():
    global x

    plt.plot(x, f(x), 'b')
    plt.plot(x, g(x), 'g')
    plt.plot(x, h(x), 'm')

def plot_area():
    plt.plot(x, [min(f(xI),g(xI),h(xI)) for xI in x], 'r')
    plt.fill_between(x, [min(f(xI),g(xI),h(xI)) for xI in x], where=(0<x)&(x<156), color='r', alpha=.5)

def forth_plot():
    ax = fig.gca()
    ax.set_aspect("equal", adjustable="box")

    plot_edges()
    
    plt.annotate(f_title, (90,130), fontsize=12, color='b') 
    plt.annotate(g_title, (90,110), fontsize=12, color='g') 
    plt.annotate(h_title, (90,90), fontsize=12, color='m') 

    plt.fill_between(x, [min(f(xI),g(xI),h(xI)) for xI in x], where=(0<x)&(x<156), color='r', alpha=.5)

    global count
    count += 1

    plt.show()

def fifth_plot():
    ax = fig.gca()
    ax.set_aspect("equal", adjustable="box")

    plot_area()
    
    plt.annotate(r'0', (5,5), fontsize=12, color='k') 
    plt.annotate(r'195000', (120,5), fontsize=12, color='k') 
    plt.annotate(r'221640', (90,78), fontsize=12, color='r') 
    plt.annotate(r'208020', (46,102), fontsize=12, color='k') 
    plt.annotate(r'183870', (5,120), fontsize=12, color='k') 

    global count
    count += 1

    plt.show()

def sixth_plot():
    ax = fig.gca()
    ax.set_aspect("equal", adjustable="box")

    plot_edges()
    plot_area()
    
    x1 = np.arange(0, 156, 1)
    x2 = np.arange(0, 156, 1)

    X1,X2 = np.meshgrid(x1, x2)

    levels = np.linspace(0, 200000, 5)

    cset = plt.contour(X1, X2, e(X1,X2), levels=levels, colors='k', linestyles='--')
    plt.clabel(cset, inline=True, fmt='%d', fontsize=10)

    plt.annotate('Fläche', (90,130), fontsize=12, color='b') 
    plt.annotate('Arbeitskraft', (90,110), fontsize=12, color='g') 
    plt.annotate('Kapital', (90,90), fontsize=12, color='m') 

    global count
    count += 1

    plt.show()

def create_plot():
    plt.axis((0,156,0,156))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.axvline(x=0, color='k', linestyle='-')

    plt.ylabel('Weizen')
    plt.xlabel('Soja')
    plt.grid()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            second_plot()
        elif count == 2:
            third_plot()
        elif count == 3:
            plt.clf()
            create_plot()
            forth_plot()
        elif count == 4:
            plt.clf()
            create_plot()
            fifth_plot()
        elif count == 5:
            plt.clf()
            create_plot()
            sixth_plot()

fig = plt.figure()

plt.connect('button_press_event', on_click)

create_plot()
first_plot()
