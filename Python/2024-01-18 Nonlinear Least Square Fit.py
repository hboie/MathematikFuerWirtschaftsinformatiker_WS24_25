import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

from matplotlib.backend_bases import MouseButton

def gaussian(x,a,x0,s):
    return a/(s*2*np.pi)*np.exp(-(x-x0)**2/(2*s**2))

def fit():
    param, param_cov = curve_fit(gaussian, x_data, y_data)
 
    print("gaussian coefficients:")
    print(param)
    print("Covariance of coefficients:")
    print(param_cov)

    plt.plot(x_data, gaussian(x_data, *param), 'r-')

    plt.show()

def on_click(event):
    if event.button is MouseButton.RIGHT:
        fit()
        
plt.figure()        

plt.connect('button_press_event', on_click)

x_data = np.linspace(0,50,50)

x0 = 23.4
sigma = 5.3
noise = 0.2
y_data = gaussian(x_data, 15, x0, sigma) + noise*np.random.rand(x_data.shape[0])

plt.scatter(x_data, y_data)

plt.show()
