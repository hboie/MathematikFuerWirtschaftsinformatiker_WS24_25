import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (xP-3)*(xP-1)*(xP+2)

def fp(xP):
    return 3*xP**2-4*xP-5

x = np.arange(-5, 5, 0.01)
y = np.arange(-10, 10, 0.01)

x1 = -0.7863
x2 = 2.1196

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, f(x), 'b')

sub1.axis((-5,5,-10,10))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('f(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(-4,4.1,2))
sub1.set_yticks(np.arange(-9,9.1,2))
sub1.grid()

sub1.axvline(x=x1, color='b', linestyle='dashed')
sub1.axvline(x=x2, color='b', linestyle='dashed')

sub1.fill_betweenx(y, x1, x2, color='b', alpha=.15)

sub1.annotate('monoton\n fallend', (0.2,-8), fontsize=11, color='b') 

sub1.fill_betweenx(y, -5, x1, color='g', alpha=.15)
sub1.fill_betweenx(y, x2, 5, color='g', alpha=.15)

sub1.annotate('monoton\n wachsend', (-4.8,6.5), fontsize=11, color='g') 
sub1.annotate('monoton\n wachsend', (2.4,-8), fontsize=11, color='g') 

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, fp(x), 'r')

sub2.axis((-5,5,-10,10))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}f(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(-4,4.1,2))
sub2.set_yticks(np.arange(-9,9.1,2))
sub2.grid()

sub2.axvline(x=x1, color='r', linestyle='dashed')
sub2.axvline(x=x2, color='r', linestyle='dashed')

sub2.annotate('-', (0.4,-3), fontsize=32, color='r') 
sub2.annotate('+', (3.7,6), fontsize=22, color='r') 
sub2.annotate('+', (-3,6), fontsize=22, color='r') 


plt.show()