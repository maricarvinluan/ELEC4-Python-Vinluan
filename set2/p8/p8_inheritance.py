
# Name: Maricar Untalan Vinluan
# Section: IV-BSIT A
# Activity: P8 - Inheritance and Polymorphism
# Date: November 22, 2026

# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hi! My name is", self.name)
        print("I am", self.age, "years old.")


# Child Class: Student
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print("===== STUDENT INFORMATION =====")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)


# Child Class: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print("===== TEACHER INFORMATION =====")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Subject:", self.subject)


# Main Program
def main():
    person1 = Student("Maricar Vinluan", 20, "2026-001", "BSIT")
    person2 = Teacher("Maria Santos", 35, "Python Programming")
    person3 = Student("Catherine Mamaril", 20, "2026-002", "BSIT")

    people = [person1, person2, person3]

    print("===== INHERITANCE AND POLYMORPHISM =====")

    for person in people:
        person.introduce()
        print()

# Inheritance allows a child class to use the attributes and methods
# of its parent class. Student and Teacher inherit from Person.
# Polymorphism allows different classes to use the same method
# with different outputs. In this program, each class has its own
# version of the introduce() method.


if __name__ == "__main__":
    main()
