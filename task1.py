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
        return "Fail"

def add_student():
    name = input("Enter Name: ")
    roll_no = input("Enter Roll No: ")
    marks1 = int(input("Enter marks of Subject 1: "))
    marks2 = int(input("Enter marks of Subject 2: "))
    marks3 = int(input("Enter marks of Subject 3: "))

    avg = (marks1 + marks2 + marks3) / 3
    grade = calculate_grade(avg)

    # dictionary student record
    student = {
        "Name": name,
        "Roll No": roll_no,
        "Marks": [marks1, marks2, marks3],
        "Average": avg,
        "Grade": grade
    }

    # save into file
    with open("students.txt", "a") as f:
        f.write(str(student) + "\n")

    print("Student record added successfully!")


def view_students():
    try:
        with open("students.txt", "r") as f:
            lines = f.readlines()
            if not lines:
                print("No student records found.")
                return
            for line in lines:
                print(line.strip())
    except FileNotFoundError:
        print("No student records file found.")


def search_student():
    roll_no = input("Enter Roll No to search: ")
    found = False
    try:
        with open("students.txt", "r") as f:
            for line in f:
                student = eval(line.strip())  # convert back to dictionary
                if student["Roll No"] == roll_no:
                    print("Student Found:", student)
                    found = True
                    break
        if not found:
            print("Student not found.")
    except FileNotFoundError:
        print("No student records file found.")


# Menu-driven program
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll No")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        break
    else:
        print("Invalid choice. Please try again.")
