
# Import libraries
import matplotlib.pyplot as plt
import numpy as np

# First set of values
y1 = [1, 5, 3, 4]

# Second set of values
y2 = [2, 4, 5, 6]

# Positions of bars
x = np.arange(len(y1))

# Draw first set of bars
plt.bar(x - 0.2, y1, width=0.4, label="A")

# Draw second set of bars
plt.bar(x + 0.2, y2, width=0.4, label="B")

# Add title
plt.title("My Bar Chart")

# Show legend
plt.legend()

# Display graph
plt.show()
