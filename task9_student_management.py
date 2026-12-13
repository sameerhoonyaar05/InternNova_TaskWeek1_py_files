# Task 9: Student Record Management System

students = []   # list of dictionaries

def add_student():
    roll = input("Enter roll number: ").strip()
    for s in students:
        if s["roll"] == roll:
            print("This roll number already exists.")
            return
    name = input("Enter name: ").strip()
    branch = input("Enter branch: ").strip()
    marks = input("Enter marks: ").strip()
    students.append({"roll": roll, "name": name, "branch": branch, "marks": marks})
    print("Student added successfully.")

def show_student(s):
    print(f"Roll: {s['roll']} | Name: {s['name']} | Branch: {s['branch']} | Marks: {s['marks']}")

def display_students():
    if not students:
        print("No records found.")
        return
    for s in students:
        show_student(s)

def search_student():
    name = input("Enter name to search: ").strip().lower()
    found = False
    for s in students:
        if s["name"].lower() == name:
            show_student(s)
            found = True
    if not found:
        print("Student not found.")

def delete_student():
    # Delete by roll number, since two students can have the same name
    roll = input("Enter roll number to delete: ").strip()
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Record deleted.")
            return
    print("Student not found.")

while True:
    print("\n===== Student Record Management System =====")
    print("1. Add  2. Display  3. Search  4. Delete  5. Exit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice, try again.")
