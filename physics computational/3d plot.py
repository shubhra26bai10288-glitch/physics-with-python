
# Import libraries
import matplotlib.pyplot as plt
import numpy as np

# Import 3D plotting support
from mpl_toolkits import mplot3d

# Create 3D axes
plt.axes(projection="3d")

# X coordinates
x = [1, 2, 3, 4, 5]

# Y coordinates
y = [3, 5, 2, 1, 4]

# Z coordinates
z = [5, 2, 1, 4, 3]

# Draw 3D line
plt.plot(x, y, z)

# Display graph
plt.show()
