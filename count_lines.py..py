
file = open("sample.txt", "r")

lines = file.readlines()

total_lines = len(lines)

print("Total number of lines:", total_lines)

file.close()
