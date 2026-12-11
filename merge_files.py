
# Read the first file
with open("file1.txt", "r") as f1:
    data1 = f1.read()

# Read the second file
with open("file2.txt", "r") as f2:
    data2 = f2.read()

# Merge both files
with open("merged.txt", "w") as output:
    output.write(data1 + "\n")
    output.write(data2)

print("Files merged successfully!")
