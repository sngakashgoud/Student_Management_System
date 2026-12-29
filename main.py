
import database


# 1. Add Student
def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Course: ")

    database.add_student(student_id, name, age, course)
    print("Student added successfully!")


# 2. Display Students

def display_students():
    students = database.get_students()

    if len(students) == 0:
        print("\nNo student records found!")
        return

    print("\n===== STUDENT DETAILS =====")

    for student in students:
        print("----------------------")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Course:", student[3])

    print("===========================")




# 3. Search Student
def search_student():
    search_id = input("Enter Student ID to search: ").strip()

    student = database.search_student(search_id)

    if student:
        print("\nStudent Found!")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Course:", student[3])
    else:
        print("Student not found!")


# 4. Update Student
def update_student():
    update_id = input("Enter Student ID to update: ")

    student = database.search_student(update_id)

    if student:
        name = input("Enter New Name: ")
        age = int(input("Enter New Age: "))
        course = input("Enter New Course: ")

        database.update_student(update_id, name, age, course)
        print("Student updated successfully!")
    else:
        print("Student not found!")


# 5. Delete Student
def delete_student():
    delete_id = input("Enter Student ID to delete: ").strip()

    student = database.search_student(delete_id)

    if student:
        database.delete_student(delete_id)
        print("Student deleted successfully!")
    else:
        print("Student not found!")

# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
