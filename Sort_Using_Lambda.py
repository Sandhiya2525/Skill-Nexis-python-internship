# Create a list
words = ["apple", "kiwi", "banana", "fig", "orange"]

# Sort using lambda key
words.sort(key=lambda x: len(x))

# Display sorted list
print("Sorted List:", words)
