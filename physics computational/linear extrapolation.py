
# Known data points
x1 = 1
y1 = 5

x2 = 4
y2 = 10

# X value outside the given range
x = 5

# Calculate extrapolated value
y = y1 + ((x-x1)/(x2-x1)) * (y2-y1)

# Display answer
print("Extrapolated value:", y)
