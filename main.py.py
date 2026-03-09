import os


# -------------------------------
# Student Class
# -------------------------------
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display_student(self):
        print(f"Name: {self.name} | Age: {self.age} | Marks: {self.marks}")


# -------------------------------
# Student Manager Class
# -------------------------------
class StudentManager:
    def __init__(self):
        self.students = []
        self.filename = "students.txt"
        self.load_from_file()

    # Add Student
    def add_student(self):
        try:
            name = input("Enter Name: ").strip()
            age = int(input("Enter Age: "))
            marks = float(input("Enter Marks: "))

            student = Student(name, age, marks)
            self.students.append(student)

            print("✅ Student added successfully!")

        except ValueError:
            print("❌ Invalid input! Age must be integer and Marks must be number.")

    # View Students
    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        for student in self.students:
            student.display_student()

    # Delete Student
    def delete_student(self):
        name = input("Enter name to delete: ").strip()
        found = False

        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                found = True
                print("✅ Student deleted successfully!")
                break

        if not found:
            print("❌ Student not found.")

    # Save to File
    def save_to_file(self):
        try:
            with open(self.filename, "w") as file:
                for student in self.students:
                    file.write(f"{student.name},{student.age},{student.marks}\n")

            print("💾 Data saved to file successfully!")

        except Exception as e:
            print("❌ Error saving file:", e)

    # Load from File
    def load_from_file(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r") as file:
                for line in file:
                    name, age, marks = line.strip().split(",")
                    student = Student(name, int(age), float(marks))
                    self.students.append(student)

        except Exception as e:
            print("❌ Error loading file:", e)


# -------------------------------
# CLI Menu
# -------------------------------
def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Save to File")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            manager.delete_student()

        elif choice == "4":
            manager.save_to_file()

        elif choice == "5":
            manager.save_to_file()
            print("👋 Exiting program...")
            break

        else:
            print("❌ Invalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
