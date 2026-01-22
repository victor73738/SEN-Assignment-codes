StudentRecordSystem

Name:Victor Godson David
Matric number:24/13560
Department: Cyber Security
Course code: SEN201

Project Overview
StudentRecordSystem is a simple, menu-driven Python command-line application used to manage student records. 
The system allows users to add, view, search, and delete student information using a straightforward and easy-to-understand implementation.

This project is designed using a single Python file, making it ideal for academic submissions and beginners learning Python and SDLC concepts.

Features
- Add a new student record
- View all student records
- Search for a student by ID
- Delete a student record
- Simple and interactive command-line interface


 Technologies Used
Programming Language: Python 3
Concepts: Dictionaries, Functions, Loops, Conditional Statements
Platform: Command Line Interface (CLI)


System Design
- The application uses a Python dictionary to store student records.
- Each student is identified using a unique Student ID.
- All operations are performed in-memory during program execution.

Data Structure Used
python
students = {
    "student_id": {
        "name": "Student Name",
        "age": 20,
        "course": "Course Name"
    }
}
