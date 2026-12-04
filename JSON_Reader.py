import json

try:
    with open("student.json", "r") as file:
        data = json.load(file)

    print("Student Details")
    print("Name:", data["name"])
    print("Roll Number:", data["roll_number"])
    print("Marks:", data["marks"])
    print("Department:", data["department"])

except FileNotFoundError:
    print("JSON file not found!")

except json.JSONDecodeError:
    print("Invalid JSON format!")
