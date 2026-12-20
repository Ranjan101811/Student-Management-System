
from database import load_students, save_students

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    department = input("Enter department: ")

    students = load_students()

    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")

def view_students():
    students = load_students()

    if not students:
        print("No students found!")
    else:
        for student in students:
            print(student)


def search_student():
    roll_no = input("Enter roll number to search: ")
    students = load_students()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found!")
            print(student)
            return

    print("Student not found!")


def update_student():
    roll_no = input("Enter roll number to update: ")
    students = load_students()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found!")

            student["name"] = input("Enter new name: ")
            student["department"] = input("Enter new department: ")

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found!")

def delete_student():
    roll_no = input("Enter roll number to delete: ")
    students = load_students()

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found!")


def main():
    while True:
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")
        

if __name__ == "__main__":
    main()
