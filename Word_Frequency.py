# Input sentence
text = input("Enter a sentence: ")

# Create an empty dictionary
frequency = {}

# Count word frequency
words = text.lower().split()

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Display result
print("Word Frequency:", frequency)
