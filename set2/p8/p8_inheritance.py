
# Name: Kaela Ashley Nicole R. Zabat
# Section: IV-BSIT-C
# Activity: P8 - Inheritance and Polymorphism
# Date: November 28, 2026


# Parent class containing common attributes.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


# Child class inheriting from Person.
class Student(Person):
    def __init__(self, name, age, course, section):
        super().__init__(name, age)
        self.course = course
        self.section = section

    # Override the introduce method.
    def introduce(self):
        print("Role: Student")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Section: {self.section}")


# Child class inheriting from Person.
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override the introduce method.
    def introduce(self):
        print("Role: Teacher")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")


def main():
    print("========================================")
    print("      INHERITANCE AND POLYMORPHISM")
    print("========================================")
    print("Name: Kaela Ashley Nicole R. Zabat")
    print("Section: IV-BSIT-C")
    print("Activity: P8")
    print("========================================")

    # Create student and teacher objects.
    student = Student("Juan Dela Cruz", 21, "BSIT", "IV-C")
    teacher = Teacher("Alex Reyes", 35, "Python Programming")

    print("\n===== STUDENT INTRODUCTION =====")
    student.introduce()

    print("\n===== TEACHER INTRODUCTION =====")
    teacher.introduce()


if __name__ == "__main__":
    main()
