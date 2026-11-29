def clean_name(name):
    """Remove extra spaces and use Title Case, so 'juan  cruz' becomes 'Juan Cruz'."""
    return " ".join(name.split()).title()


def add_student(students, name):
    name = clean_name(name)
    if name == "":
        print("Name cannot be empty.")
    elif name in students:
        print(f"{name} is already in the records.")
    else:
        students.add(name)
        print(f"{name} was added.")


def remove_student(students, name):
    name = clean_name(name)
    if name in students:
        students.remove(name)
        print(f"{name} was removed.")
    else:
        print(f"{name} was not found.")


def search_students(students, keyword):
    keyword = keyword.strip().lower()
    matches = [name for name in sorted(students) if keyword in name.lower()]
    if matches:
        print(f"Found {len(matches)} match(es):")
        for number, name in enumerate(matches, start=1):
            print(f"{number}. {name}")
    else:
        print("No matching students found.")


def display_students(students):
    if not students:
        print("No students yet.")
        return
    print("\n--- Student List ---")
    for number, name in enumerate(sorted(students), start=1):
        print(f"{number}. {name}")
    print(f"Total students: {len(students)}")


# ---------- Menu ----------
students = set()  # a set, so duplicates are blocked automatically

while True:
    print("\n=== Student Record Manager ===")
    print("1. Add student")
    print("2. Remove student")
    print("3. Search student")
    print("4. Display all students")
    print("5. Exit")
    choice = input("Choose (1-5): ")

    if choice == "1":
        add_student(students, input("Name to add: "))
    elif choice == "2":
        remove_student(students, input("Name to remove: "))
    elif choice == "3":
        search_students(students, input("Search for: "))
    elif choice == "4":
        display_students(students)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 5.")


# A list is an ordered collection that allows duplicates, while a set is
# unordered and does not allow duplicates. I used a set for `students` because
# it blocks duplicate names automatically. I used a list when displaying and
# searching, because sorted(students) gives me a list in alphabetical order that
# I can number and loop through. So the set keeps the records clean, and the
# list is for showing them.
