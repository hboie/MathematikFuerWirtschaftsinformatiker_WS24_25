import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return xP**3/(xP-1)**2

def fp(xP):
    return (xP**3-3*xP**2)/(xP-1)**3

x_n = np.arange(-5, 0.99, 0.01)
x_p = np.arange(1.01, 5, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x_n, f(x_n), 'b')
sub1.plot(x_p, f(x_p), 'b')

sub1.axis((-5,5,-7,15))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('f(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(-5,5.1,1))
sub1.set_yticks(np.arange(-7,15.1,2))
sub1.grid()

sub1.annotate(r'$\frac{x^3}{(x-1)^2}$', (-3.7,10), fontsize=18, color='b')
sub1.annotate(r'$x \in \mathbb{R}\setminus\{1\}$', (2.4,-6), fontsize=12, color='k')  

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x_n, fp(x_n), 'r')
sub2.plot(x_p, fp(x_p), 'r')

sub2.axis((-5,5,-7,10))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}f(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(-5,5.1,1))
sub2.set_yticks(np.arange(-7,10.1,2))
sub2.grid()

sub2.annotate(r'$\frac{x^3-3x^2}{(x-1)^3}$', (-3.5,-4), fontsize=18, color='r')    
sub2.annotate(r'$x \in \mathbb{R}\setminus\{1\}$', (2.4,-6), fontsize=12, color='k')  

plt.show()