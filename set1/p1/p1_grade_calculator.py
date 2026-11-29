PASSING_AVERAGE = 75


def get_grade(prompt):
    """Ask for one grade. Keeps asking until it is 0-100. Blank input returns None."""
    while True:
        text = input(prompt)
        if text == "":
            return None
        try:
            grade = float(text)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if 0 <= grade <= 100:
            return grade
        print("Grade must be from 0 to 100.")


def enter_grades():
    """Collect grades from the user and return them as a list."""
    student_grades = []
    while True:
        grade = get_grade(f"Grade {len(student_grades) + 1} (press Enter to finish): ")
        if grade is None:
            return student_grades
        student_grades.append(grade)


def compute_average(student_grades):
    total = sum(student_grades)
    return total / len(student_grades)


def get_highest(student_grades):
    return max(student_grades)


def get_lowest(student_grades):
    return min(student_grades)


def get_status(student_grades):
    average = compute_average(student_grades)
    return "PASSED" if average >= PASSING_AVERAGE else "FAILED"


def show_results(student_grades):
    if not student_grades:
        print("No grades yet. Choose option 1 first.")
        return
    average = compute_average(student_grades)
    print("\n--- Results ---")
    print(f"Grades  : {student_grades}")
    print(f"Average : {average:.2f}")
    print(f"Highest : {get_highest(student_grades)}")
    print(f"Lowest  : {get_lowest(student_grades)}")
    print(f"Status  : {get_status(student_grades)}")


# ---------- Menu ----------
grades = []  # global variable

while True:
    print("\n=== Student Grade Calculator ===")
    print("1. Enter grades")
    print("2. View results")
    print("3. Exit")
    choice = input("Choose (1-3): ")

    if choice == "1":
        grades = enter_grades()
    elif choice == "2":
        show_results(grades)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")


# A local variable is a variable you make inside a function, so only that
# function can use it. In my program, `total` inside compute_average() is local,
# and if I try to print it outside the function, I get an error. A global
# variable is made outside of all the functions, like `grades` in my menu, so
# it can be used anywhere in the file. I pass `grades` to my functions as a
# parameter instead of using it directly, so each function stays simple.