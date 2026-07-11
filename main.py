import json
import os
FILE_NAME = "students.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)
students = load_data()

def add_student():
    sid = input("Enter Student ID: ")
    if sid in students:
        print("Student ID already exists.")
        return
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")
    students[sid] = {
        "Name": name,
        "Age": age,
        "Course": course,
        "Marks": marks
    }
    save_data(students)
    print("Student Added Successfully!")

def view_students():
    if not students:
        print("No student records found.")
        return
    print("\nStudent Records")
    print("-"*50)
    for sid, details in students.items():
        print(f"ID: {sid}")
        print(f"Name: {details['Name']}")
        print(f"Age: {details['Age']}")
        print(f"Course: {details['Course']}")
        print(f"Marks: {details['Marks']}")
        print("-"*50)

def search_student():
    sid = input("Enter Student ID: ")
    if sid in students:
        print("\nStudent Details")
        print("-" * 30)
        print("ID :", sid)
        print("Name :", students[sid]["Name"])
        print("Age :", students[sid]["Age"])
        print("Course :", students[sid]["Course"])
        print("Marks :", students[sid]["Marks"])
    else:
        print("Student not found.")

def update_student():
    sid = input("Enter Student ID: ")
    if sid not in students:
        print("Student Not Found.")
        return
    students[sid]["Name"] = input("Enter New Name: ")
    students[sid]["Age"] = input("Enter New Age: ")
    students[sid]["Course"] = input("Enter New Course: ")
    students[sid]["Marks"] = input("Enter New Marks: ")
    save_data(students)
    print("Student Updated Successfully!")

def delete_student():
    sid = input("Enter Student ID: ")
    if sid in students:
        del students[sid]
        save_data(students)
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found.")
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1.Add Student")
    print("2.View Students")
    print("3.Search Student")
    print("4.Update Student")
    print("5.Delete Student")
    print("6.Exit")
    choice = input("Enter Choice: ")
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
        print("Thank You!")
        break
    else:
        print("Invalid Choice")