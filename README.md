Student Management System
Overview

The Student Management System is a desktop application developed using Python and Tkinter. It allows users to manage student records through a simple graphical user interface. Student information is stored in a JSON file, making the application lightweight and easy to use without requiring a database.

The application supports basic CRUD (Create, Read, Update, Delete) operations and provides an efficient way to maintain student information.

Features
Add new student records
Search students using Student ID
Update existing student information
Delete student records
Display all student records in a table
Store data in a JSON file
User-friendly graphical interface built with Tkinter
Input validation and error handling using message boxes
Technologies Used
Python 3
Tkinter
ttk (Treeview)
JSON
OS Module
Project Structure
Student-Management-System/
│
├── student_management.py
├── student.json
├── README.md
└── screenshots/
Installation
1. Clone the repository
git clone https://github.com/your-username/Student-Management-System.git
2. Navigate to the project folder
cd Student-Management-System
3. Run the application
python student_management.py
How It Works
Enter the student's ID, Name, Course, and Mobile Number.
Click Add to save a new record.
Use Search to find a student by ID.
Select a record from the table to edit or delete it.
Click Update to save changes.
Click Delete to remove a student record.
Click Clear to reset the input fields.
Data Storage

Student records are stored locally in a file named student.json.

Each record follows the structure below:

{
    "id": "101",
    "name": "John Doe",
    "course": "Python",
    "mobile": "9876543210"
}
Screenshots

Add screenshots of the application in this section.

Example:

screenshots/
    home.png
Future Improvements
Login and authentication system
Course management
Student attendance management
Marks and grade management
Export data to Excel or PDF
SQLite/MySQL database integration
Improved user interface
Search by Name and Course
Sorting and filtering options
Learning Outcomes

This project helped in understanding:

Python GUI development using Tkinter
CRUD operations
JSON file handling
Event-driven programming
Treeview widget implementation
Input validation
Python functions and modular programming
