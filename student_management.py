
class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email
        self.age = age
        self.department = department
        self.__marks = []

    def display_info(self):
        print("\n----- Student Information -----")
        print(f"Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Email: {self.__email}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print(f"Student Type: {self.get_student_type()}")

    # Method Overloading using *args
    def calculate_result(self, *marks):
        if marks:
            self.__marks = list(marks)

        if not self.__marks:
            print("No marks available!")
            return

        total = sum(self.__marks)
        average = total / len(self.__marks)

        if average >= 80:
            grade = "A+"
        elif average >= 70:
            grade = "A"
        elif average >= 60:
            grade = "B"
        elif average >= 50:
            grade = "C"
        else:
            grade = "F"

        print("\n----- Academic Result -----")
        print(f"Total Marks: {total}")
        print(f"Average Marks: {average:.2f}")
        print(f"Grade: {grade}")

    def get_student_type(self):
        return "General Student"


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"

    def display_info(self):
        super().display_info()
        print(f"Semester: {self.semester}")


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"

    def display_info(self):
        super().display_info()
        print(f"Research Topic: {self.research_topic}")


# Creating Objects

student1 = UndergraduateStudent(
    "Rahim",
    "101",
    "rahim@gmail.com",
    22,
    "CSE",
    "6th Semester"
)

student2 = GraduateStudent(
    "Karim",
    "102",
    "karim@gmail.com",
    25,
    "CSE",
    "Artificial Intelligence"
)


# Display Student Information

student1.display_info()
student1.calculate_result(85, 90, 80)

student2.display_info()
student2.calculate_result(75, 80, 85)


# Polymorphism

print("\n----- Polymorphism -----")

students = [student1, student2]

for student in students:
    print(f"{student.name}: {student.get_student_type()}")
