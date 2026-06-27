#1. Imports
# 2. Window
# 3. Variables
# 4. JSON Functions
#    - load_data()
#    - save_data()
# 5. Utility Functions
#    - clear_fields()
#    - display_data()
# 6. CRUD Functions
#    - add_student()
#    - search_student()
#    - update_student()
#    - delete_student()
# 7. Labels
# 8. Entry Widgets
# 9. Buttons
# 10. Treeview
# 11. display_data()
# 12. root.mainloop()

#-----------------------------PROJECT START-----------------------------
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import json
import os

# ------------------- WINDOW -------------------

root = Tk()
root.title("Student Management System")
root.geometry("900x600")
root.resizable(True,True)

# ------------------- VARIABLES -------------------

idVar = StringVar()
nameVar = StringVar()
courseVar = StringVar()
mobileVar = StringVar()

# ------------------- FILE HANDLING -------------------

def load_data():
    if os.path.exists("student.json"):
        with open("student.json", "r") as file:
            return json.load(file)
    return []

def save_data(data):
    with open("student.json", "w") as file:
        json.dump(data, file, indent=4)

# ------------------- CLEAR -------------------

def clear_fields():
    idVar.set("")
    nameVar.set("")
    courseVar.set("")
    mobileVar.set("")

# ------------------- DISPLAY -------------------

def display_data():
    tree.delete(*tree.get_children())
    students = load_data()

    for student in students:
        tree.insert("", END, values=(
            student["id"],
            student["name"],
            student["course"],
            student["mobile"]
        )
                    )

# ------------------- SELECT ROW -------------------

def select_record(event):
    selected = tree.focus()
    values = tree.item(selected, "values")

    if values:
        idVar.set(values[0])
        nameVar.set(values[1])
        courseVar.set(values[2])
        mobileVar.set(values[3])

# ------------------- ADD -------------------

def add_student():
    sid = idVar.get()
    name = nameVar.get()
    course = courseVar.get()
    mobile = mobileVar.get()

    if sid == "" or name == "" or course == "" or mobile == "":
        messagebox.showerror("Error", "All Fields Required")
        return

    students = load_data()

    for student in students:
        if student["id"] == sid:
            messagebox.showerror("Error", "Student ID Already Exists")
            return

    students.append({
        "id": sid,
        "name": name,
        "course": course,
        "mobile": mobile
    })

    save_data(students)
    display_data()
    clear_fields()

    messagebox.showinfo("Success", "Student Added Successfully")

# ------------------- SEARCH -------------------

def search_student():
    sid = idVar.get()

    if sid == "":
        messagebox.showerror("Error", "Enter Student ID")
        return

    students = load_data()

    for student in students:
        if student["id"] == sid:
            nameVar.set(student["name"])
            courseVar.set(student["course"])
            mobileVar.set(student["mobile"])

            messagebox.showinfo("Success", "Student Found")
            return

    messagebox.showerror("Error", "Student Not Found")

# ------------------- UPDATE -------------------

def update_student():
    sid = idVar.get()
    name = nameVar.get()
    course = courseVar.get()
    mobile = mobileVar.get()

    if sid == "" or name == "" or course == "" or mobile == "":
        messagebox.showerror("Error", "All Fields Required")
        return

    students = load_data()

    for student in students:
        if student["id"] == sid:
            student["name"] = name
            student["course"] = course
            student["mobile"] = mobile

            save_data(students)
            display_data()

            messagebox.showinfo("Success", "Student Updated Successfully")
            return

    messagebox.showerror("Error", "Student Not Found")

# ------------------- DELETE -------------------

def delete_student():
    sid = idVar.get()

    if sid == "":
        messagebox.showerror("Error", "Enter Student ID")
        return

    students = load_data()

    for student in students:
        if student["id"] == sid:
            students.remove(student)

            save_data(students)
            display_data()
            clear_fields()

            messagebox.showinfo("Success", "Student Deleted Successfully")
            return

    messagebox.showerror("Error", "Student Not Found")

# ------------------- UI -------------------

l1 = Label(root, text="ID")
l1.grid(row=0, column=0, padx=10, pady=10)
e1 = Entry(root, textvariable=idVar)
e1.grid(row=0, column=1)

l2 = Label(root, text="Name")
l2.grid(row=0, column=2, padx=10, pady=10)
e2 = Entry(root, textvariable=nameVar)
e2.grid(row=0, column=3)

l3 = Label(root, text="Course")
l3.grid(row=0, column=4, padx=10, pady=10)
e3 = Entry(root, textvariable=courseVar)
e3.grid(row=0, column=5)

l4 = Label(root, text="Mobile")
l4.grid(row=0, column=6, padx=10, pady=10)
e4 = Entry(root, textvariable=mobileVar)
e4.grid(row=0, column=7)

# ------------------- BUTTONS -------------------

b1 = Button(root, text="Add", command=add_student)
b1.grid(row=1, column=0, pady=10)
b2 = Button(root, text="Search", command=search_student)
b2.grid(row=1, column=1)
b3 = Button(root, text="Update", command=update_student)
b3.grid(row=1, column=2)
b4 = Button(root, text="Delete", command=delete_student)
b4.grid(row=1, column=3)
b5 = Button(root, text="Clear", command=clear_fields)
b5.grid(row=1, column=4)

# ------------------- TREEVIEW -------------------

columns = ("ID", "Name", "Course", "Mobile")

tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.grid(row=3, column=0, columnspan=8, padx=10, pady=20)

tree.bind("<ButtonRelease-1>", select_record)

# ------------------- LOAD DATA INIT -------------------

display_data()

# ------------------- MAIN LOOP -------------------

root.mainloop()