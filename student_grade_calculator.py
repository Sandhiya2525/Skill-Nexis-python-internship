def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


print("STUDENT GRADE CALCULATOR")

marks = []

for i in range(1, 4):
    mark = float(input(f"Enter subject {i} marks: "))
    marks.append(mark)

average = calculate_average(marks)
grade = calculate_grade(average)

print("Average:", average)
print("Grade:", grade)
