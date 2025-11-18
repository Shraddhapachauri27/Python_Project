import json
import os

# File to store data
DATA_FILE = "students.json"

# Load existing data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

# Save data
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Calculate grade
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

# Add student
def add_student():
    data = load_data()
    
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    
    print("Enter marks for 5 subjects:")
    marks = []
    for i in range(1, 6):
        m = float(input(f"Enter marks for Subject {i}: "))
        marks.append(m)
    
    total = sum(marks)
    avg = total / 5
    grade = calculate_grade(avg)
    
    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "total": total,
        "average": avg,
        "grade": grade
    }
    
    data.append(student)
    save_data(data)
    print("Student added successfully!")

# View all students
def view_students():
    data = load_data()
    
    if not data:
        print("No records found.")
        return
    
    print("\n---- Student Records ----")
    for s in data:
        print(f"Roll: {s['roll']}, Name: {s['name']}, Total: {s['total']}, Average: {s['average']:.2f}, Grade: {s['grade']}")
    print()

# Search student by roll number
def search_student():
    roll = input("Enter roll number to search: ")
    data = load_data()
    
    for s in data:
        if s["roll"] == roll:
            print("\n---- Student Found ----")
            print(f"Name: {s['name']}")
            print(f"Marks: {s['marks']}")
            print(f"Total: {s['total']}")
            print(f"Average: {s['average']:.2f}")
            print(f"Grade: {s['grade']}")
            return
    print("Student not found.")

# Main menu
def main():
    while True:
        print("\n===== Student Grade Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")

# Run program
main()
