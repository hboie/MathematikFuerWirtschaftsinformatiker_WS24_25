import numpy as np
import matplotlib.pyplot as plt

def G(xP):
    return -22+10*xP+0.125*xP**2-0.002*xP**3

def Gp(xP):
    return 10+0.25*xP-0.006*xP**2

x = np.arange(0, 100, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, G(x), 'r')

sub1.axis((0,100,0,1000))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('G(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(0,100.1,10))
sub1.set_yticks(np.arange(0,1000.1,100))

sub1.annotate(r'$-22+10x+\frac{1}{8}x^2-\frac{1}{500}x^3$', (5,800), fontsize=14, color='r') 

sub1.axvline(x=66.6666, color='r', linestyle='dashed')

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, Gp(x), 'c')

sub2.axis((0,100,-50,50))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}G(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(0,100.1,10))
sub2.set_yticks(np.arange(-50,50.1,10))

sub2.annotate(r'$10+\frac{1}{4}x-\frac{3}{500}x^2$', (10,30), fontsize=14, color='c') 

sub2.axvline(x=66.6666, color='c', linestyle='dashed')

plt.show()