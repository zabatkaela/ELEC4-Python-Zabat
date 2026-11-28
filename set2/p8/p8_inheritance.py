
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


# Main program.
def main():
    print("========================================")
    print("      INHERITANCE AND POLYMORPHISM")
    print("========================================")
    print("Name: Kaela Ashley Nicole R. Zabat")
    print("Section: IV-BSIT-C")
    print("Activity: P8")
    print("========================================")

    # Create objects from different classes.
    student1 = Student("Juan Dela Cruz", 21, "BSIT", "IV-C")
    student2 = Student("Maria Santos", 22, "BSIT", "IV-C")
    teacher = Teacher("Alex Reyes", 35, "Python Programming")

    # Store different objects in one list.
    people = [student1, student2, teacher]

    # Demonstrate polymorphism using the same method.
    print("\n===== POLYMORPHISM DEMONSTRATION =====")

    for person in people:
        person.introduce()
        print("-" * 40)

    print("Program completed successfully!")


if __name__ == "__main__":
    main()


# Explanation:
# Inheritance is demonstrated when the Student and Teacher classes
# inherit the name and age attributes from the Person class.
# Both child classes use super().__init__() to initialize these
# common attributes without repeating the same code.
# Polymorphism is demonstrated when different objects are placed
# in one list and the same introduce() method is called in a loop.
# Even though the method name is the same, each object produces
# a different output depending on its class.
