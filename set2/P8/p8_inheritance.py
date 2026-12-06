class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name}, and I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, course, grade):
        super().__init__(name, age)
        self.course = course
        self.grade = grade

    def introduce(self):
        print(f"Hello! I am {self.name}, {self.age}, a {self.course} student with a grade of {self.grade}.")


class Teacher(Person):
    def __init__(self, name, age, subject, years_teaching):
        super().__init__(name, age)
        self.subject = subject
        self.years_teaching = years_teaching

    def introduce(self):
        print(f"Good day! I am Prof. {self.name}. I have taught {self.subject} for {self.years_teaching} years.")


def main():
    people = [
        Person("Ana Garcia", 30),
        Student("Juan Dela Cruz", 19, "BSIT", 88.5),
        Student("Maria Santos", 18, "BSCS", 91),
        Teacher("Pedro Reyes", 45, "Programming", 15),
        Teacher("Luis Mendoza", 38, "Mathematics", 9),
    ]

    for person in people:
        person.introduce()


main()

# This program shows inheritance because Student and Teacher are child classes of Person,
# so they receive the name and age attributes by calling super().__init__() and then add
# their own attributes (course/grade and subject/years_teaching). It shows polymorphism
# because Student and Teacher each override introduce() with a different output.
# All the objects are placed in one list, and the loop calls person.introduce() on each one,
# and Python automatically runs the correct version for each object's class.
