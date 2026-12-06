class Subject:
    def __init__(self, code, title, units):
        self.code = code
        self.title = title
        self.units = units

    def display_info(self):
        print(f"  {self.code} - {self.title} ({self.units} units)")


class Student:
    school_name = "Sample National College"

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        print(f"  Invalid grade '{new_grade}' for {self.name}. Grade must be a number from 0 to 100.")
        return False

    def update_info(self, name=None, grade=None):
        if name is not None:
            self.name = name
        if grade is not None:
            self.set_grade(grade)

    def display_info(self):
        print(f"  ID: {self.student_id} | Name: {self.name} | Grade: {self.__grade}")


class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []
        self.subjects = []

    def add_student(self, student):
        self.students.append(student)

    def add_subject(self, subject):
        self.subjects.append(subject)

    def average_grade(self):
        if len(self.students) == 0:
            return 0
        total = 0
        for student in self.students:
            total += student.get_grade()
        return total / len(self.students)

    def display_section(self):
        print(f"\n===== {Student.school_name} =====")
        print(f"Section: {self.section_name}")
        print("\nSubjects:")
        for subject in self.subjects:
            subject.display_info()
        print("\nStudents:")
        for student in self.students:
            student.display_info()
        print(f"\nSection average: {self.average_grade():.2f}")


def main():
    student1 = Student("2024-001", "Juan Dela Cruz", 88.5)
    student2 = Student("2024-002", "Maria Santos", 91)
    student3 = Student("2024-003", "Pedro Reyes", 85)

    section = Section("BSIT 1-A")
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    section.add_subject(Subject("IT101", "Programming 1", 3))
    section.add_subject(Subject("IT102", "Computer Fundamentals", 3))
    section.add_subject(Subject("MATH101", "Discrete Mathematics", 3))

    print("--- Before updating ---")
    section.display_section()

    print("\n--- Updating Pedro Reyes ---")
    student3.update_info(name="Pedro A. Reyes", grade=90)

    print("\n--- Trying invalid grades ---")
    student1.set_grade(150)
    student2.set_grade("abc")

    print(f"\nJuan's grade is still {student1.get_grade()}")

    print("\n--- After updating ---")
    section.display_section()


main()
