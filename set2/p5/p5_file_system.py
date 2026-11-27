
# Name: Kaela Ashley Nicole R. Zabat
# Section: IV-BSIT-C
# Activity: P5 - Student Information File System
# Date: November 27, 2026

from pathlib import Path
import csv

# Set the location of the student records file.
FILE_NAME = Path(__file__).resolve().parent / "students.txt"


# Load existing student records.
def load_records():
    try:
        with open(FILE_NAME, "r", encoding="utf-8", newline="") as file:
            return list(csv.reader(file))

    except FileNotFoundError:
        return []


# Display all student records.
def display_records(records):
    if not records:
        print("\nNo student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in records:
        print(f"Student ID: {student[0]}")
        print(f"Full Name: {student[1]}")
        print(f"Course/Section: {student[2]}")
        print(f"General Average: {student[3]}")
        print("-" * 35)

    print(f"Total Students: {len(records)}")


# Validate the student's general average.
def get_average():
    while True:
        try:
            average = float(input("General Average: "))

            if not 0 <= average <= 100:
                print("Average must be between 0 and 100.")
                continue

            return f"{average:.2f}"

        except ValueError:
            print("Invalid input. Please enter a number.")


# Find a student using their student ID.
def find_student(records, student_id):
    for student in records:
        if student[0].lower() == student_id.lower():
            return student

    return None


# Add a new student and append the record to the file.
def add_student(records):
    print("\n===== ADD STUDENT =====")

    student_id = input("Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if find_student(records, student_id):
        print("Student ID already exists.")
        return

    name = input("Full Name: ").strip()
    course = input("Course/Section: ").strip()
    average = get_average()

    if not name or not course:
        print("Name and course/section cannot be empty.")
        return

    student = [student_id, name, course, average]

    with open(FILE_NAME, "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(student)

    records.append(student)
    print("Student record successfully saved!")


# Search for a student by ID.
def search_student(records):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID: ").strip()
    student = find_student(records, student_id)

    if student:
        print("Student found!")
        display_records([student])

    else:
        print("Student record not found.")


# Save all student records to the file.
def save_records(records):
    with open(FILE_NAME, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(records)


# Update an existing student's information.
def update_student(records):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID: ").strip()
    student = find_student(records, student_id)

    if student is None:
        print("Student record not found.")
        return

    print("\nCurrent information:")
    display_records([student])

    print("\nEnter new information:")
    name = input("New Full Name: ").strip()
    course = input("New Course/Section: ").strip()
    average = get_average()

    if not name or not course:
        print("Name and course/section cannot be empty.")
        return

    student[1] = name
    student[2] = course
    student[3] = average

    save_records(records)
    print("Student record successfully updated!")


# Main program and menu.
def main():
    records = load_records()

    print("========================================")
    print("    STUDENT INFORMATION FILE SYSTEM")
    print("========================================")
    print("Name: Kaela Ashley Nicole R. Zabat")
    print("Section: IV-BSIT-C")
    print("Activity: P5")
    print("========================================")
    print(f"Loaded student records: {len(records)}")

    while True:
        print("\n============= MAIN MENU =============")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")
        print("=====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(records)

        elif choice == "2":
            display_records(records)

        elif choice == "3":
            search_student(records)

        elif choice == "4":
            update_student(records)

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
