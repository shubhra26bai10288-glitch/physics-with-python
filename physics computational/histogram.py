
# Import library
import matplotlib.pyplot as plt

# Age data
ages = [2, 5, 70, 40, 30, 45, 50, 45,
        43, 40, 44, 60, 7, 13, 57, 18,
        90, 77, 32, 21, 20, 40]

# Define range
data_range = (0, 100)

# Number of groups
bins = 10

# Create histogram
plt.hist(ages, bins, data_range,
         edgecolor="black")

# Axis names
plt.xlabel("Age")
plt.ylabel("Number of People")

# Graph title
plt.title("Histogram")

# Display graph
plt.show()
