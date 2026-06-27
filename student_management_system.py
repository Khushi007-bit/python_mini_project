import csv

# empty dictionary to store student record
students = {}

# function to load data from csv file
def load_data():
    try:
        file = open("students.csv", "r")
        reader = csv.reader(file)

        for row in reader:
            roll_no = int(row[0])

            students[roll_no] = {
                "Name": row[1],
                "Percentage": float(row[2]),
                "Grade": row[3]
            }

        file.close()

    except:
        print("No previous records found")

# function to save data into csv file
def save_data():
    file = open("students.csv", "w", newline="")
    writer = csv.writer(file)

    for roll_no, details in students.items():
        writer.writerow([
            roll_no,
            details["Name"],
            details["Percentage"],
            details["Grade"]
        ])

    file.close()

# function to calculate grade
def calculate_grade(per):
    if per >= 80:
        return "A"
    elif per >= 60:
        return "B"
    elif per >= 40:
        return "C"
    else:
        return "Fail"

# function to show menu
def show_menu():
    print("======Student Management System======")
    print("1.Add Student")
    print("2.View All")
    print("3.Search")
    print("4.Update")
    print("5.Delete")
    print("6.Exit")

# function to add student
def add_student():
    roll_no = int(input("Enter roll no="))
    name = input("Enter student name=")

    marks = []

    for i in range(5):
        mark = int(input("Enter marks of subject="))
        marks.append(mark)

    per = sum(marks) / 5
    grade = calculate_grade(per)

    students[roll_no] = {
        "Name": name,
        "marks": marks,
        "Percentage": per,
        "Grade": grade
    }

    save_data()
    print("Student Added Successfully")

# function to view student
def view_all():
    for roll_no, details in students.items():
        print("\nRoll no=", roll_no, "details=", details)

# function to search student
def search_student():
    roll_no = int(input("Enter the roll no="))

    if roll_no in students:
        print(students[roll_no])
    else:
        print("Student Not Found!")

# function to update student record
def update_student():
    roll_no = int(input("Enter roll no="))

    if roll_no in students:
        name = input("Enter new name=")

        marks = []

        for i in range(5):
            mark = int(input("Enter marks of subject="))
            marks.append(mark)

        per = sum(marks) / 5
        grade = calculate_grade(per)

        students[roll_no] = {
            "Name": name,
            "marks": marks,
            "Percentage": per,
            "Grade": grade
        }

        save_data()
        print("Record updated successfully")

    else:
        print("Student not found!")

# function to delete student record
def delete_student():
    roll_no = int(input("Enter roll no to delete="))

    if roll_no in students:
        del students[roll_no]
        save_data()
        print("Record deleted successfully")
    else:
        print("Student not found!")

# load records on startup
load_data()

# Main Program
while True:
    show_menu()

    choice = int(input("Enter your choice="))

    if choice == 1:
        add_student()

    elif choice == 2:
        view_all()

    elif choice == 3:
        search_student()

    elif choice == 4:
        update_student()

    elif choice == 5:
        delete_student()

    elif choice == 6:
        print("Program ended")
        break

    else:
        print("Invalid choice")