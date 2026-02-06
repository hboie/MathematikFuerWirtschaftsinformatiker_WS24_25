import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return np.exp(np.sqrt(xP**2+1))

def fp(xP):
    return xP*np.exp(np.sqrt(xP**2+1))/np.sqrt(xP**2+1)

x = np.arange(-5, 5, 0.01)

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

sub1.annotate(r'$e^\sqrt{x^2+1}$', (-4,3), fontsize=16, color='b')    

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, fp(x), 'r')

sub2.axis((-5,5,-10,10))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}f(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(-4,4.1,2))
sub2.set_yticks(np.arange(-9,9.1,2))

sub2.annotate(r'$\frac{x\cdot e^\sqrt{x^2+1}}{\sqrt{x^2+1}}$', (-4,3), fontsize=16, color='r')    

plt.show()