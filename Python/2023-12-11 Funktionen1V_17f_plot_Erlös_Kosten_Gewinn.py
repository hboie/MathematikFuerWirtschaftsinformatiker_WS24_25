import numpy as np
import matplotlib.pyplot as plt

def p(xP):
    return 35-0.125*xP

def R(xP):
    return p(xP)*x

def C(xP):
    return 22+25*xP-0.25*xP**2+0.002*xP**3

def G(xP):
    return R(xP)-C(xP)

x = np.arange(0, 100, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, R(x), 'b')
sub1.plot(x, C(x), 'g')

sub1.axis((0,100,0,3000))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('R(x) und C(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(0,100.1,10))
sub1.set_yticks(np.arange(0,3000.1,500))

plt.annotate(r'$R(x)=(35-\frac{1}{8}x)\cdot x$', (3,2200), fontsize=14, color='b') 
sub1.annotate(r'$C(x)=22-25x-\frac{1}{4}x^2+\frac{1}{500}x^3$', (23,200), fontsize=14, color='g') 

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, G(x), 'r')

sub2.axis((0,100,0,1000))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$G(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(0,100.1,10))
sub2.set_yticks(np.arange(0,1000.1,100))

sub2.annotate(r'$G(x)=-22+10x+\frac{1}{8}x^2-\frac{1}{500}x^3$', (5,800), fontsize=14, color='r') 

plt.show()