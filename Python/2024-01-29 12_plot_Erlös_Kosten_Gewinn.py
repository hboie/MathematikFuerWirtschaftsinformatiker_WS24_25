import numpy as np
import matplotlib.pyplot as plt

def p(xP):
    return 995-2*xP

def E(xP):
    return p(xP)*xP

def Kf(xP):
    return 450

def Kv(xP):
    return 455-1/2*xP

def K(xP):
    return Kv(xP)*xP+Kf(xP)

def G(xP):
    return E(xP)-K(xP)

x = np.arange(0, 250, 0.1)

fig = plt.figure(figsize=(5,7))

sub1 = fig.add_subplot(2,1,1)

sub1.plot(x, E(x), 'b')
sub1.plot(x, K(x), 'g')

sub1.axis((0,250,0,150000))

sub1.axhline(y=0, color='k', linestyle='-')
sub1.axvline(x=0, color='k', linestyle='-')
sub1.set_ylabel('E(x) und K(x)')
sub1.set_xlabel('x')
sub1.set_xticks(np.arange(0,250.1,25))

sub2 = fig.add_subplot(2,1,2)

sub2.plot(x, G(x), 'r')

sub2.axis((0,250,0,60000))

sub2.axhline(y=0, color='k', linestyle='-')
sub2.axvline(x=0, color='k', linestyle='-')
sub2.set_ylabel(r'$G(x)$')
sub2.set_xlabel('x')
sub2.set_xticks(np.arange(0,250.1,25))

m=180
Gmax=G(m)
print(Gmax)

plt.show()