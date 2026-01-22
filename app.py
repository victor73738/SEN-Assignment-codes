students = {}

def add_student():
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Student ID already exists.")
        return

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    students[student_id] = {
        "name": name,
        "age": age,
        "course": course
    }
    print("Student record added successfully.")

def view_students():
    if not students:
        print("No student records found.")
        return

    for sid, info in students.items():
        print(f"ID: {sid}, Name: {info['name']}, Age: {info['age']}, Course: {info['course']}")

def search_student():
    student_id = input("Enter Student ID to search: ")
    if student_id in students:
        info = students[student_id]
        print(f"ID: {student_id}, Name: {info['name']}, Age: {info['age']}, Course: {info['course']}")
    else:
        print("Student not found.")

def delete_student():
    student_id = input("Enter Student ID to delete: ")
    if student_id in students:
        del students[student_id]
        print("Student record deleted.")
    else:
        print("Student not found.")

def main():
    while True:
        print("\nStudent Record System")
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
            print("Exiting Student Record System.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()