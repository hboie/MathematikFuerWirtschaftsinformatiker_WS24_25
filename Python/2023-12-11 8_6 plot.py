import numpy as np
import matplotlib.pyplot as plt

def E(xP):
    return 168000+2600*xP-100*xP**2

def Ep(xP):
    return -200*xP+2600

x = np.arange(0, 45, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, E(x), 'b')

sub1.axis((0,45,0,190000))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('f(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(0,45.1,10))
sub1.set_yticks(np.arange(0,190000.1,25000))
sub1.grid()

sub1.annotate(r'$168000-2600x-100x^2$', (2,25000), fontsize=14, color='b')

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, Ep(x), 'r')

sub2.axis((0,45,-3000,3000))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}f(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(0,45.1,10))
sub2.set_yticks(np.arange(-3000,3000.1,1000))
sub2.grid()

sub2.annotate(r'$-200x^2+2600$', (20,1500), fontsize=14, color='r')    

plt.show()