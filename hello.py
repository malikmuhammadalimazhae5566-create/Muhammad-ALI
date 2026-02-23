# Student Management System

students = []

def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    
    student = {
        "roll_no": roll_no,
        "name": name,
        "department": department
    }
    
    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if not students:
        print("No students found.\n")
        return
    
    print("\n--- Student List ---")
    for student in students:
        print(f"Roll No: {student['roll_no']}, Name: {student['name']}, Department: {student['department']}")
    print()


def search_student():
    roll_no = input("Enter Roll Number to search: ")
    
    for student in students:
        if student["roll_no"] == roll_no:
            print("Student Found:")
            print(f"Roll No: {student['roll_no']}")
            print(f"Name: {student['name']}")
            print(f"Department: {student['department']}\n")
            return
    
    print("Student not found.\n")


def delete_student():
    roll_no = input("Enter Roll Number to delete: ")
    
    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            print("Student deleted successfully!\n")
            return
    
    print("Student not found.\n")


def menu():
    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


menu()