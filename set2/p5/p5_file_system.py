
# Name: Kaela Ashley Nicole R. Zabat
# Section: IV-BSIT-C
# Activity: P5 - Student Information File System
# Date: November 27, 2026

from pathlib import Path
import csv

# Store the text file in the same folder as the program.
FILE_NAME = Path(__file__).resolve().parent / "students.txt"


# Load existing student records from the file.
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


def main():
    records = load_records()

    print("========================================")
    print("    STUDENT INFORMATION FILE SYSTEM")
    print("========================================")
    print("Name: Kaela Ashley Nicole R. Zabat")
    print("Section: IV-BSIT-C")
    print("Activity: P5")
    print("========================================")

    display_records(records)


if __name__ == "__main__":
    main()
