import csv
import os

filename = "students.csv"

# Create CSV file if it does not exist
if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll Number", "Name", "Marks"])

while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Display Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        marks = input("Enter Marks: ")

        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([roll, name, marks])

        print("Student added successfully!")

    # Search Student
    elif choice == "2":
        roll = input("Enter Roll Number to search: ")
        found = False

        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            for student in reader:
                if student["Roll Number"] == roll:
                    print("Student Found!")
                    print(student)
                    found = True
                    break

        if not found:
            print("Student not found!")

    # Delete Student
    elif choice == "3":
        roll = input("Enter Roll Number to delete: ")
        students = []
        found = False

        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            for student in reader:
                if student["Roll Number"] == roll:
                    found = True
                else:
                    students.append(student)

        if found:
            with open(filename, "w", newline="") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=["Roll Number", "Name", "Marks"]
                )
                writer.writeheader()
                writer.writerows(students)

            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # Display Students
    elif choice == "4":
        with open(filename, "r") as file:
            reader = csv.DictReader(file)

            print("\nStudent Records:")
            for student in reader:
                print(student)

    # Exit
    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
