# Student Academic Record Management System
# Main data structure 
students = {}
# calculation based on average
def calculate_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 65:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"
# Add a student
def add_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print(" Student ID already exists.")
        return

    name = input("Enter Full Name: ")
    student_class = input("Enter Class: ")

    subjects = {}
    print("Enter at least 3 subjects and marks")

    for i in range(3):
        subject = input(f"Subject {i+1} name: ")
        while True:
            try:
                mark = int(input(f"Enter marks for {subject}: "))
                if 0 <= mark <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

        subjects[subject] = mark

    students[student_id] = {
        "name": name,
        "class": student_class,
        "subjects": subjects
    }

# View all students
def view_all_students():
    if not students:
        print(" No students found.")
        return

    print("\n--- Student List ---")
    for sid, info in students.items():
        print(f"ID: {sid} | Name: {info['name']}")


# View student report
def view_student_report():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print(" Student not found.")
        return

    student = students[student_id]
    subjects = student["subjects"]

    total = sum(subjects.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    print("\n--- Student Report ---")
    print("Name:", student["name"])
    print("Class:", student["class"])
    print("Subjects & Marks:")
    for subject, mark in subjects.items():
        print(f"  {subject}: {mark}")

    print("Total Marks:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)


# update marks
def update_marks():
    student_id = input("Enter Student ID: ")

    if student_id not in students:
        print(" Student not found.")
        return

    subject = input("Enter subject name to update: ")

    if subject not in students[student_id]["subjects"]:
        print(" Subject not found.")
        return

    while True:
        try:
            new_mark = int(input("Enter new marks: "))
            if 0 <= new_mark <= 100:
                break
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

# Delete student
def delete_student():
    student_id = input("Enter Student ID to delete: ")

    if student_id in students:
        del students[student_id]
        print("student found.")
    else:
        print("Student not found.")

# Ranking the students by average

def rank_students():
    if not students:
        print("No students to rank.")
        return

    averages = []
    for sid, info in students.items():
        avg = sum(info["subjects"].values()) / len(info["subjects"])
        averages.append((sid, info["name"], avg))

    averages.sort(key=lambda x: x[2], reverse=True)

    print("\n--- Student Rankings ---")
    for rank, data in enumerate(averages, start=1):
        print(f"{rank}. {data[1]} (Average: {round(data[2], 2)})")


# Main menu loop
def main():
    while True:
        print("\n STUDENT ACADEMIC RECORD SYSTEM ")
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Student Report")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Rank Students (Bonus)")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            view_student_report()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            rank_students()
        elif choice == "7":
            print("👋 Exiting program. Goodbye!")
            break
        else:
            print(" Invalid choice. Try again.")