import numpy as np
import matplotlib.pyplot as plt

def C(xP):
    return 22+25*xP-0.25*xP**2+0.002*xP**3

def Cp(xP):
    return 25-0.5*xP+0.006*xP**2

x = np.arange(0, 100, 0.01)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, C(x), 'g')

sub1.axis((0,100,0,3000))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('C(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(0,100.1,10))
sub1.set_yticks(np.arange(0,3000.1,500))

sub1.annotate(r'$22+25x-\frac{1}{4}x^2+\frac{1}{500}x^3$', (10,2200), fontsize=14, color='g') 

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, Cp(x), 'r')

sub2.axis((0,100,0,50))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$\frac{d}{dx}C(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(0,100.1,10))
sub2.set_yticks(np.arange(0,50.1,10))

sub2.annotate(r'$25-\frac{1}{2}x+\frac{3}{500}x^2$', (10,40), fontsize=14, color='r') 

plt.show()