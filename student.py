import json
import os

FILE = "student_records.json"

def load_data():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_student(data):
    name = input("Enter student name: ").strip()
    if name in data:
        print("Student already exists!\n")
    else:
        data[name] = {"grades": [], "present": 0, "absent": 0}
        print(f"Student '{name}' added.\n")

def mark_attendance(data):
    name = input("Enter student name: ").strip()
    if name not in data:
        print("Student not found.\n")
        return

    status = input("Mark Present or Absent (P/A): ").upper().strip()

    if status == "P":
        data[name]["present"] += 1
        print(f"{name} marked Present.\n")
    elif status == "A":
        data[name]["absent"] += 1
        print(f"{name} marked Absent.\n")
    else:
        print("Invalid input. Enter P or A.\n")

def add_grade(data):
    name = input("Enter student name: ").strip()
    if name not in data:
        print("Student not found.\n")
        return

    try:
        grade = float(input("Enter grade: "))
        data[name]["grades"].append(grade)
        print("Grade added.\n")
    except ValueError:
        print("Invalid grade input.\n")

def show_records(data):
    if not data:
        print("No student records found.\n")
        return

    print("\n----------- Student Records -----------")
    for name, info in data.items():
        grades = info["grades"]
        avg = sum(grades) / len(grades) if grades else 0
        print(f"""
Name: {name}
Grades: {grades}
Average Grade: {avg:.2f}
Present: {info["present"]}
Absent: {info["absent"]}
----------------------------------------""")
    print()

def main():
    data = load_data()

    while True:
        print("=== Student Grade & Attendance Tracker ===")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. Add Grade")
        print("4. Show All Records")
        print("5. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student(data)
        elif choice == "2":
            mark_attendance(data)
        elif choice == "3":
            add_grade(data)
        elif choice == "4":
            show_records(data)
        elif choice == "5":
            save_data(data)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()
