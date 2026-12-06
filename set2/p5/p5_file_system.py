
# Name: Maricar Untalan Vinluan
# Section: IV-BSIT A
# Activity: P5 - Student Information File System
# Date: November 22, 2026

FILE_NAME = "students.txt"


def load_students():
    students = []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    try:
                        student = {
                            "id": data[0],
                            "name": data[1],
                            "course": data[2],
                            "average": float(data[3])
                        }
                        students.append(student)
                    except ValueError:
                        print("A record with invalid data was skipped.")

    except FileNotFoundError:
        print("No existing student records found. Starting with an empty list.")

    return students


def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )


def find_student(students, student_id):
    for student in students:
        if student["id"].lower() == student_id.lower():
            return student

    return None


def get_average():
    while True:
        try:
            average = float(input("Enter General Average (0-100): "))

            if 0 <= average <= 100:
                return average
            else:
                print("Average must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")


def add_student(students):
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if find_student(students, student_id):
        print("Student ID already exists!")
        return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if not name or not course:
        print("Name and Course/Section cannot be empty.")
        return

    average = get_average()

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    students.append(student)
    save_students(students)

    print("Student record added and saved successfully!")


def display_students(students):
    print("\n===== ALL STUDENT RECORDS =====")

    if not students:
        print("No student records available.")
        return

    for student in students:
        print("------------------------------")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])

    print("------------------------------")
    print("Total Students:", len(students))


def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID to search: ").strip()
    student = find_student(students, student_id)

    if student:
        print("\nStudent record found!")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])
    else:
        print("Student record not found.")


def update_student(students):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID to update: ").strip()
    student = find_student(students, student_id)

    if not student:
        print("Student record not found.")
        return

    print("\nCurrent Student Information:")
    print("Full Name:", student["name"])
    print("Course/Section:", student["course"])
    print("General Average:", student["average"])

    print("\nEnter the new information.")

    name = input("Enter New Full Name: ").strip()
    course = input("Enter New Course/Section: ").strip()

    if not name or not course:
        print("Name and Course/Section cannot be empty.")
        return

    average = get_average()

    student["name"] = name
    student["course"] = course
    student["average"] = average

    save_students(students)

    print("Student record updated and saved successfully!")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            print("Thank you for using the Student Information System!")
            break

        else:
            print("Invalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()

