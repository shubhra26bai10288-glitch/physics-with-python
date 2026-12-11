
# Import libraries
import matplotlib.pyplot as plt
import numpy as np

# Generate x values
feature_x = np.linspace(0, 3, 30)

# Generate y values
feature_y = np.linspace(0, 3, 30)

# Create coordinate grid
X, Y = np.meshgrid(feature_x, feature_y)

# Calculate Z values
Z = X**2 + Y**2

# Create filled contour plot
plt.contourf(X, Y, Z)

# Axis names
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

# Title
plt.title("Contour Plot")

# Display graph
plt.show()
