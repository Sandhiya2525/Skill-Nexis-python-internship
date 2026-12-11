
import pandas as pd

# Load CSV file
data = pd.read_csv("students.csv")

# Display the complete data
print("Student Data:")
print(data)

# Display first five rows
print("\nFirst 5 Rows:")
print(data.head())

# Display basic information
print("\nData Information:")
print(data.info())

# Calculate average marks
print("\nAverage Marks:")
print(data["Marks"].mean())

# Find highest marks
print("\nHighest Marks:")
print(data["Marks"].max())
