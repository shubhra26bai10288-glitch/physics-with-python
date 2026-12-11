
# First known point
x1 = 2
y1 = 4

# Second known point
x2 = 6
y2 = 7

# Required X value
x = 4

# Calculate interpolated Y
y = y1 + ((x-x1)/(x2-x1)) * (y2-y1)

# Display result
print("Interpolated value:", y)
