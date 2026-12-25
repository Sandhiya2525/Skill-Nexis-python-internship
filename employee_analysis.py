
import pandas as pd

class EmployeeAnalyzer:

    def __init__(self, filename):
        self.filename = filename
        self.df = None

    def load_data(self):
        try:
            self.df = pd.read_csv(self.filename)
            print("Employee data loaded successfully!")

        except FileNotFoundError:
            print("CSV file not found!")

    def display_data(self):
        if self.df is not None:
            print("\nEmployee Records:")
            print(self.df)

    def average_salary(self):
        if self.df is not None:
            avg = self.df["Salary"].mean()
            print("Average Salary:", round(avg, 2))

    def department_count(self):
        if self.df is not None:
            print("\nDepartment Count:")
            print(self.df["Department"].value_counts())

    def filter_salary(self):
        if self.df is not None:
            threshold = float(input("Enter salary threshold: "))

            result = self.df[
                self.df["Salary"] > threshold
            ]

            print("\nEmployees above salary threshold:")
            print(result)

            return result

    def export_data(self):
        result = self.filter_salary()

        if result is not None:
            result.to_csv(
                "high_salary_employees.csv",
                index=False
            )
            print("Data exported successfully!")

# Main Program

analyzer = EmployeeAnalyzer("employees.csv")

while True:

    print("\n===== EMPLOYEE DATA ANALYSIS =====")
    print("1. Load Employee Data")
    print("2. Display Employee Records")
    print("3. Average Salary")
    print("4. Department Count")
    print("5. Filter Employees")
    print("6. Export Filtered Data")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        analyzer.load_data()

    elif choice == "2":
        analyzer.display_data()

    elif choice == "3":
        analyzer.average_salary()

    elif choice == "4":
        analyzer.department_count()

    elif choice == "5":
        analyzer.filter_salary()

    elif choice == "6":
        analyzer.export_data()

    elif choice == "7":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
