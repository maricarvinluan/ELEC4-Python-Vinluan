
# Name: Maricar Untalan Vinluan
# Section: IV-BSIT A
# Activity: P7 - Student Management System with Classes
# Date: November 22, 2026

class Student:
    def __init__(self, student_id, name, course):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0

    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("Grade:", self.__grade)

    def update_info(self, name, course):
        self.name = name
        self.course = course

    # Method to read the private grade
    def get_grade(self):
        return self.__grade

    # Method to change the private grade
    def change_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade! Grade must be from 0 to 100.")


class Subject:
    def __init__(self, subject_name):
        self.subject_name = subject_name

    def display_subject(self):
        print("Subject:", self.subject_name)


class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\n===== SECTION:", self.section_name, "=====")

        for student in self.students:
            print("--------------------")
            student.display_info()


def main():
    subject = Subject("Python Programming")
    section = Section("IV-BSIT A")

    student1 = Student("2026-001", "Maricar Vinluan", "BSIT")
    student2 = Student("2026-002", "Catherine Mamaril", "BSIT")
    student3 = Student("2026-003", "Matthew", "BSIT")

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("===== STUDENT MANAGEMENT SYSTEM =====")

    subject.display_subject()

    # Set student grades
    student1.change_grade(95)
    student2.change_grade(90)
    student3.change_grade(88)

    # Read the private grade using get_grade()
    print("\n===== GET STUDENT GRADE =====")
    print("Maricar's Grade:", student1.get_grade())

    # Update student information
    print("\n===== UPDATE STUDENT =====")
    student2.update_info("Catherine Mamaril", "BSIT - Updated")
    print("Student information updated!")

    # Test invalid grade
    print("\n===== INVALID GRADE TEST =====")
    student1.change_grade(150)

    # Display all students
    section.display_students()


if __name__ == "__main__":
    main()
