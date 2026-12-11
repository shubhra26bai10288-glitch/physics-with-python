
# Import library
import matplotlib.pyplot as plt

# Categories
activities = ["Eat", "Sleep", "Work", "Play"]

# Values of categories
slices = [3, 7, 8, 6]

# Colors
colors = ["red", "yellow", "green", "blue"]

# Create pie chart
plt.pie(slices, labels=activities,
        colors=colors, autopct="%1.2f%%")

# Display graph
plt.show()
