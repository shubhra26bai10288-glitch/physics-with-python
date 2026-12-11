
# Import library
import matplotlib.pyplot as plt

# First line data
x1 = [1, 2, 3, 4]
y1 = [1, 2, 3, 4]

# Draw first line
plt.plot(x1, y1, label="Line 1")

# Second line data
x2 = [1, 2, 3, 4]
y2 = [4, 3, 2, 1]

# Draw second line
plt.plot(x2, y2, label="Line 2")

# Axis names
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

# Graph title
plt.title("Two Lines on Same Graph")

# Display line names
plt.legend()

# Show graph
plt.show()
