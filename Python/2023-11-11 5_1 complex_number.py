import numpy as np
import matplotlib.pyplot as plt

z1 = -2+1j
z2 = 1+2j

fig = plt.figure()
ax = fig.gca()

ax.set_xlim([-5,5])
ax.set_ylim([-5,5])

ax.set_xlabel("Re(z)")
ax.set_ylabel("Im(z)")

ax.quiver(-5, 0, 10, 0, scale_units ='xy', scale=1, color='k') # x-axis
ax.quiver(0, -5, 0, 10, scale_units ='xy', scale=1, color='k') # y-axis

plt.xticks(np.arange(-5, 5.1, step=1))
plt.yticks(np.arange(-5, 5.1, step=1))

plt.grid()

ax.quiver(0, 0, z1.real, z1.imag, scale_units ='xy', angles='xy', scale=1, color="b")
ax.annotate(r'$z_1$', (-2.5,1.3), fontsize=14, color='b')

ax.quiver(0, 0, z2.real, z2.imag, scale_units ='xy', angles='xy', scale=1, color="g")
ax.annotate(r'$z_2$', (1.5,2.3), fontsize=14, color='g')

z3 = z1+z2

ax.quiver(0, 0, z3.real, z3.imag, scale_units ='xy', angles='xy', scale=1, color="r")
ax.annotate(r'$z_1+z_2$', (-1.5,3.3), fontsize=14, color='r')

z4 = z1*z2

ax.quiver(0, 0, z4.real, z4.imag, scale_units ='xy', angles='xy', scale=1, color="c")
ax.annotate(r'$z_1 \cdot z_2$', (-4.5,-3.5), fontsize=14, color='c')

plt.show()
