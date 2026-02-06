import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return xP**3 - 4*xP**2 - 3*xP

def fp(xP):
    return 3*xP**2 - 8*xP - 3

x = np.arange(-4, 8, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, f(x), 'b')

sub1.axis((-4,8,-7,15))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('f(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(-4,8.1,1))
sub1.set_yticks(np.arange(-20,15.1,5))
sub1.grid()

sub1.annotate(r'$x^3-4x^2-3x$', (0.4,10), fontsize=14, color='b')

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, fp(x), 'r')

sub2.axis((-4,8,-11,9))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}f(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(-4,8.1,1))
sub2.set_yticks(np.arange(-11,9.1,2))
sub2.grid()

sub2.annotate(r'$3x^2-8x-3$', (4,-8.8), fontsize=14, color='r')   

plt.show()