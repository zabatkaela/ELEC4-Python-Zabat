
# Name: Kaela Ashley Nicole R. Zabat
# Section: IV-BSIT-C
# Activity: P7 - Student Management System with Classes
# Date: November 28, 2026


# Class representing a student.
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    # Read the private grade attribute.
    def get_grade(self):
        return self.__grade

    # Update the grade only if the value is valid.
    def set_grade(self, grade):
        if isinstance(grade, (int, float)) and 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade. Grade must be from 0 to 100.")
        return False

    # Update student information.
    def update_info(self, name, grade):
        if self.set_grade(grade):
            self.name = name
            print("Student information successfully updated!")
            return True

        print("Student information was not changed.")
        return False

    # Display student information.
    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Full Name: {self.name}")
        print(f"Grade: {self.get_grade():.2f}")
        print("-" * 35)


# Class representing a school subject.
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"Subject: {self.subject_code} - {self.subject_name}")


# Class representing a section with students and a subject.
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"\nSection: {self.section_name}")
        self.subject.display_subject()
        print(f"Total Students: {len(self.students)}")
        print("=" * 35)

        for student in self.students:
            student.display_info()


# Main program.
def main():
    print("========================================")
    print("       STUDENT MANAGEMENT SYSTEM")
    print("========================================")
    print("Name: Kaela Ashley Nicole R. Zabat")
    print("Section: IV-BSIT-C")
    print("Activity: P7")
    print("========================================")

    # Create a subject and section.
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT-C", subject)

    # Create three student objects using sample data.
    student1 = Student("2026-001", "Juan Dela Cruz", 92)
    student2 = Student("2026-002", "Maria Santos", 87)
    student3 = Student("2026-003", "Angela Reyes", 98)

    # Add students to the section.
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display original student records.
    print("\n===== ORIGINAL STUDENT RECORDS =====")
    section.display_students()

    # Update one student's information.
    print("\n===== UPDATING STUDENT INFORMATION =====")
    print(f"Student ID: {student2.student_id}")
    print(f"Previous Grade: {student2.get_grade():.2f}")

    student2.update_info("Maria Santos", 95)

    print(f"Updated Grade: {student2.get_grade():.2f}")

    # Demonstrate private attribute validation.
    print("\n===== INVALID GRADE TEST =====")
    print("Attempting to change the grade to 105...")

    student2.set_grade(105)

    print(f"Grade remains: {student2.get_grade():.2f}")

    # Display all students after updating.
    print("\n===== FINAL STUDENT RECORDS =====")
    section.display_students()

    print("Program completed successfully!")


if __name__ == "__main__":
    main()
