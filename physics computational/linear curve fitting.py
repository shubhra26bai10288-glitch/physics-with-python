
# Import required libraries
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

# Define straight-line equation
def line(x, A, B):
    return A*x + B

# Given X data
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Given Y data
y = [2, 4, 5, 7, 6, 8, 9, 11, 12, 12]

# Convert lists into NumPy arrays
x = np.asarray(x)
y = np.asarray(y)

# Find best-fit parameters
parameters, covariance = curve_fit(line, x, y)

# Extract A and B
fit_A = parameters[0]
fit_B = parameters[1]

# Print calculated values
print("A =", fit_A)
print("B =", fit_B)

# Calculate fitted Y values
fit_y = line(x, fit_A, fit_B)

# Show original data points
plt.scatter(x, y, color="green", label="Data")

# Draw best-fit line
plt.plot(x, fit_y, label="Best Fit")

# Show legend
plt.legend()

# Display graph
plt.show()
