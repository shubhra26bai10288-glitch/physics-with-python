
# Import libraries
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Define Gaussian function
def Gauss(x, A, B):
    y = A * np.exp(-x**2 / B)
    return y

# Given X data
xdata = [-10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10]

# Given Y data
ydata = [1, 3, 7, 12, 16, 18, 16, 12, 7, 3, 1]

# Convert data into arrays
xdata = np.asarray(xdata)
ydata = np.asarray(ydata)

# Find best-fit parameters
parameters, covariance = curve_fit(
    Gauss, xdata, ydata
)

# Extract A and B
fit_A = parameters[0]
fit_B = parameters[1]

# Print values
print("A =", fit_A)
print("B =", fit_B)

# Calculate fitted values
fit_y = Gauss(xdata, fit_A, fit_B)

# Display original data points
plt.scatter(xdata, ydata, label="Data")

# Display fitted Gaussian curve
plt.plot(xdata, fit_y, label="Gaussian Fit")

# Show legend
plt.legend()

# Display graph
plt.show()
