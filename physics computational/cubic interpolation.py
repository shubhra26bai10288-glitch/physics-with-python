
# Import NumPy
import numpy as np

# Four known X values
x = [10, 15, 20, 22.5]

# Four known Y values
y = [227.04, 362.78, 517.35, 602.97]

# Find cubic polynomial coefficients
coeff = np.polyfit(x, y, 3)

# Required X value
required_x = 16

# Calculate estimated Y
result = np.polyval(coeff, required_x)

# Display result
print("Estimated value:", result)
