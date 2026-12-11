
# Import libraries
import matplotlib.pyplot as plt
import numpy as np

# X values
x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Y values
y = [2, 4, 5, 7, 6, 8, 9, 11, 12, 12]

# Create scatter plot
plt.scatter(x, y)

# Axis names
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

# Title
plt.title("Scatter Plot")

# Set x-axis intervals
plt.xticks(np.arange(min(x), max(x) + 1, 1))

# Display graph
plt.show()
