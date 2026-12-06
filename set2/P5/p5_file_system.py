FILENAME = "students.txt"


def load_students():
    students = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                if len(parts) == 4:
                    student = {
                        "id": parts[0],
                        "name": parts[1],
                        "course": parts[2],
                        "average": float(parts[3]),
                    }
                    students.append(student)
        print(f"Loaded {len(students)} record(s) from {FILENAME}.")
    except FileNotFoundError:
        print(f"{FILENAME} not found. Starting with an empty list.")
    return students


def save_all_students(students):
    with open(FILENAME, "w") as file:
        for s in students:
            file.write(f"{s['id']}|{s['name']}|{s['course']}|{s['average']}\n")


def append_student(student):
    with open(FILENAME, "a") as file:
        file.write(
            f"{student['id']}|{student['name']}|{student['course']}|{student['average']}\n"
        )


def ask_text(message):
    while True:
        text = input(message).strip()
        if text == "":
            print("This cannot be empty. Please try again.")
        elif "|" in text:
            print("The '|' character is not allowed. Please try again.")
        else:
            return text


def ask_average(message):
    while True:
        try:
            average = float(input(message))
            if average < 0 or average > 100:
                print("Average must be between 0 and 100.")
            else:
                return average
        except ValueError:
            print("Invalid input! Please type a number (example: 88.5).")


def find_student(students, student_id):
    for s in students:
        if s["id"] == student_id:
            return s
    return None


def show_student(s):
    print(f"  ID:      {s['id']}")
    print(f"  Name:    {s['name']}")
    print(f"  Course:  {s['course']}")
    print(f"  Average: {s['average']}")


def add_student(students):
    print("\n--- Add Student ---")
    student_id = ask_text("Student ID: ")

    if find_student(students, student_id) is not None:
        print("That ID already exists. Use the update option instead.")
        return

    name = ask_text("Full name: ")
    course = ask_text("Course/Section: ")
    average = ask_average("General average: ")

    student = {"id": student_id, "name": name, "course": course, "average": average}
    students.append(student)
    append_student(student)
    print("Student added and saved!")


def display_all(students):
    print("\n--- All Students ---")
    if len(students) == 0:
        print("No records yet.")
        return
    for s in students:
        show_student(s)
        print("  ------------------")


def search_student(students):
    print("\n--- Search Student ---")
    student_id = ask_text("Enter student ID: ")
    s = find_student(students, student_id)
    if s is None:
        print("Student not found.")
    else:
        print("Student found:")
        show_student(s)


def update_student(students):
    print("\n--- Update Student ---")
    student_id = ask_text("Enter the ID of the student to update: ")
    s = find_student(students, student_id)

    if s is None:
        print("Student not found.")
        return

    print("Current information:")
    show_student(s)
    print("(Press Enter to keep the current value.)")

    new_name = input("New full name: ").strip()
    if new_name != "" and "|" not in new_name:
        s["name"] = new_name

    new_course = input("New course/section: ").strip()
    if new_course != "" and "|" not in new_course:
        s["course"] = new_course

    new_average = input("New general average: ").strip()
    if new_average != "":
        try:
            value = float(new_average)
            if 0 <= value <= 100:
                s["average"] = value
            else:
                print("Average must be 0-100. Keeping the old average.")
        except ValueError:
            print("Invalid number. Keeping the old average.")

    save_all_students(students)
    print("Student updated and saved!")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by ID")
        print("4. Update student")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


main()
