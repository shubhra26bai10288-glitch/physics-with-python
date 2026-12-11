
# Import NumPy
import numpy as np

# Three known X values
x = [10, 15, 20]

# Three known Y values
y = [227.04, 362.78, 517.35]

# Find polynomial coefficients
coeff = np.polyfit(x, y, 2)

# Required X value
required_x = 16

# Calculate estimated Y
result = np.polyval(coeff, required_x)

# Display result
print("Estimated value:", result)
