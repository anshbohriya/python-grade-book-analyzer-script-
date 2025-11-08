"""
-------------------------------------------------------------
Title: Gradebook Analyzer
Author: [Your Name]
Date: [Current Date]
Description:
    This program collects students' marks, performs statistical
    analysis, assigns grades, identifies pass/fail students,
    and displays results in a formatted table. It also allows
    the user to re-run analysis or exit through a menu system.
-------------------------------------------------------------
"""

# --------------------------- Imports ----------------------------
import statistics

# --------------------------- Functions --------------------------

def calculate_average(marks_dict):
    """Calculate the average of all marks."""
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    """Calculate the median of all marks."""
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    """Find the student(s) with the highest mark."""
    max_score = max(marks_dict.values())
    top_students = [name for name, mark in marks_dict.items() if mark == max_score]
    return max_score, top_students

def find_min_score(marks_dict):
    """Find the student(s) with the lowest mark."""
    min_score = min(marks_dict.values())
    low_students = [name for name, mark in marks_dict.items() if mark == min_score]
    return min_score, low_students

def assign_grades(marks_dict):
    """Assign letter grades based on score ranges."""
    grades = {}
    for name, mark in marks_dict.items():
        if mark >= 90:
            grades[name] = "A"
        elif mark >= 80:
            grades[name] = "B"
        elif mark >= 70:
            grades[name] = "C"
        elif mark >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades

def count_grade_distribution(grades_dict):
    """Count how many students got each grade."""
    distribution = {}
    for grade in grades_dict.values():
        distribution[grade] = distribution.get(grade, 0) + 1
    return distribution

def display_table(marks_dict, grades_dict):
    """Display a formatted table of results."""
    print("\nName\t\tMarks\tGrade")
    print("-" * 30)
    for name, mark in marks_dict.items():
        print(f"{name:<12}{mark:<8}{grades_dict[name]}")
    print("-" * 30)

def pass_fail_lists(marks_dict):
    """Return separate lists for passed and failed students."""
    passed_students = [name for name, m in marks_dict.items() if m >= 40]
    failed_students = [name for name, m in marks_dict.items() if m < 40]
    return passed_students, failed_students

# --------------------------- Main Program -------------------------

def main():
    print("========================================")
    print("   Welcome to the Gradebook Analyzer!   ")
    print("========================================")

    while True:
        print("\nMain Menu:")
        print("1. Enter new student data")
        print("2. Exit")

        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "2":
            print("Goodbye! Have a great day!")
            break

        elif choice == "1":
            # ---- Task 2: Data Entry ----
            marks = {}
            num_students = int(input("\nHow many students are in the class? "))

            for i in range(num_students):
                name = input(f"Enter name of student #{i+1}: ").strip()
                mark = float(input(f"Enter marks for {name}: "))
                marks[name] = mark

            # ---- Task 3: Statistical Analysis ----
            avg = calculate_average(marks)
            med = calculate_median(marks)
            max_score, top_students = find_max_score(marks)
            min_score, low_students = find_min_score(marks)

            print("\n--- Statistical Analysis ---")
            print(f"Average Marks: {avg:.2f}")
            print(f"Median Marks: {med:.2f}")
            print(f"Highest Score: {max_score} ({', '.join(top_students)})")
            print(f"Lowest Score: {min_score} ({', '.join(low_students)})")

            # ---- Task 4: Grade Assignment ----
            grades = assign_grades(marks)
            distribution = count_grade_distribution(grades)

            print("\n--- Grade Distribution ---")
            for grade, count in sorted(distribution.items()):
                print(f"Grade {grade}: {count} student(s)")

            # ---- Task 5: Pass/Fail ----
            passed, failed = pass_fail_lists(marks)

            print("\n--- Pass/Fail Summary ---")
            print(f"Passed Students ({len(passed)}): {', '.join(passed) if passed else 'None'}")
            print(f"Failed Students ({len(failed)}): {', '.join(failed) if failed else 'None'}")

            # ---- Task 6: Table Display ----
            print("\n--- Results Table ---")
            display_table(marks, grades)

            # Option to rerun
            again = input("\nWould you like to analyze another class? (y/n): ").lower()
            if again != 'y':
                print("Thank you for using the Gradebook Analyzer!")
                break

        else:
            print("Invalid choice. Please try again.")

# --------------------------- Run Program --------------------------

if __name__ == "__main__":
    main()
