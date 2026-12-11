
import matplotlib.pyplot as plt

# Sample data
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 180, 200]

# Create line graph
plt.plot(months, sales, marker="o", color="blue")

# Add title and labels
plt.title("Monthly Sales Report")
plt.xlabel("Months")
plt.ylabel("Sales")

# Display grid
plt.grid(True)

# Display graph
plt.show()
