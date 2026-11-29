import student_utils                           # style 1: import module
from student_utils import get_highest, get_lowest  # style 2: from module import name
from datetime import datetime                 # built-in module


def enter_grades():
    """Ask for grades (0-100) until the user presses Enter on a blank line."""
    grades = []
    while True:
        text = input(f"Grade {len(grades) + 1} (press Enter to finish): ")
        if text == "":
            if grades:
                return grades
            print("Please enter at least one grade.")
            continue
        try:
            grade = float(text)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if 0 <= grade <= 100:
            grades.append(grade)
        else:
            print("Grade must be from 0 to 100.")


def main():
    grades = enter_grades()

    print("\n--- Grade Report ---")
    print(f"Generated : {datetime.now():%B %d, %Y %I:%M %p}")
    print(f"Grades    : {grades}")
    print(f"Average   : {student_utils.compute_average(grades):.2f}")
    print(f"Highest   : {get_highest(grades)}")
    print(f"Lowest    : {get_lowest(grades)}")
    print(f"Status    : {student_utils.get_status(grades)}")


if __name__ == "__main__":
    main()
