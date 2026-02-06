import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (2*xP**3-3*xP)/(xP**2-xP)

def fp(xP):
    return (2*xP**4-4*xP**3+3*xP**2)/(xP**2-xP)**2

def fp2(xP):
    return (1-2*xP)*(2*xP**3-3*xP)/(xP**2-xP)**2+(6*xP**2-3)/(xP**2-xP)

x_p = np.arange(-5, 0.99, 0.01)
x_n = np.arange(1.01, 5, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x_p, f(x_p), 'b')
sub1.plot(x_n, f(x_n), 'b')

sub1.axis((-5,5,-15,15))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('f(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(-4,4.1,2))
sub1.set_yticks(np.arange(-14,14.1,5))

sub1.annotate(r'$\frac{2x^3-3x}{x^2-x}$', (-4,6), fontsize=16, color='b')    

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x_p, fp(x_p), 'r')
sub2.plot(x_n, fp(x_n), 'r')

sub2.plot(x_p, fp2(x_p), 'g')
sub2.plot(x_n, fp2(x_n), 'g')

sub2.axis((-5,5,-15,15))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}f(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(-4,4.1,2))
sub2.set_yticks(np.arange(-14,14.1,5))

sub2.annotate(r'$\frac{2x^4-4x^3+3x^2}{(x^2-x)^2}$', (-4,-5), fontsize=16, color='r')    

plt.show()