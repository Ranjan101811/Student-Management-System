def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    department = input("Enter department: ")

    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department
    }

    print("Student added successfully!")
    print(student)

add_student()