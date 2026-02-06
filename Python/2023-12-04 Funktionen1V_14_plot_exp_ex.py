import numpy as np
import matplotlib.pyplot as plt

def f(xP):
    return (1+0.1)**xP

def g(xP):
    return (1-0.1)**xP

x = np.arange(-20, 20, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, f(x), 'b')

sub1.axis((-5,20,-2,10))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('f(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(-4,19.1,5))
sub1.set_yticks(np.arange(-2,10.1,2))

sub1.annotate(r'$(1+0.1)^x$', (2,8), fontsize=16, color='b')    

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, g(x), 'r')

sub2.axis((-5,20,-1,2))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel('g(x)')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(-4,20.1,2))
sub2.set_yticks(np.arange(-1,1.1,1))

sub2.annotate(r'$(1-0.1)^x$', (8,1.2), fontsize=16, color='r')    

plt.show()