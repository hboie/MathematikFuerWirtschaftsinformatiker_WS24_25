import numpy as np
import matplotlib.pyplot as plt

from matplotlib.backend_bases import MouseButton

count = 0

n = np.linspace(0, 10, 10)

x = np.linspace(0, 10, 100)

def plot_arith():
    global n
    
    a1 = 300+n*12

    plt.plot(n, a1, 'v', color='b');

    plt.annotate(r'$a_n=300+12n$', (6.5, 350), fontsize=14, color='b')    

    global count
    count += 1

    plt.show()

def plot_geom():
    global n
    
    a2 = 300*1.04**n

    plt.plot(n, a2, '^', color='r');

    plt.annotate(r'$a_n=300*1,04^n$', (1.5, 410), fontsize=14, color='r')    

    global count
    count += 1

    plt.show()

def plot_func():
    global x
    
    f1 = 300+x*12
    f2 = 300*1.04**x

    plt.plot(x, f1, color='b');
    plt.plot(x, f2, color='r');

    plt.annotate(r'$f(x)=300+12x$', (6.5, 350), fontsize=14, color='b')    
    plt.annotate(r'$g(x)=300*1,04^x$', (1.5, 410), fontsize=14, color='r')    

    global count
    count += 1

    plt.show()
    
def create_plt():
    plt.axis((-0.5,10.5,280,450))

    plt.axhline(y=0, color='k', linestyle='-')
    plt.xticks(np.arange(0,10.1,1))
    plt.yticks(np.arange(280,450,10))
    plt.grid()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        global count
        if count == 1:
            plot_geom()
        elif count == 2:
            plt.clf()
            create_plt()
            plt.ylabel('$y$')
            plt.xlabel('$x$')
            plot_func()
        
plt.connect('button_press_event', on_click)

create_plt()
plt.ylabel('$a_n$')
plt.xlabel('$n$')

plot_arith()