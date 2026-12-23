class Student:
    def __init__(self, student_id: int, name: str, marks: float):
        self.student_id = student_id
        self.name = name
        self.marks = marks

class StudentManagement:
    def __init__(self):
        self.students = {}

    def add_student(self, student: Student) -> None:
        if student.student_id in self.students:
            print("Student already exists")
        else:
            self.students[student.student_id] = student
            print("Student added successfully")

    def view_students(self) -> None:
        for student in self.students.values():
            print(
                student.student_id,
                student.name,
                student.marks
            )

    def calculate_average(self) -> float:
        if not self.students:
            return 0.0

        total = sum(
            student.marks
            for student in self.students.values()
        )

        return total / len(self.students)

    def search_student(self, student_id: int):
        return self.students.get(student_id)

def main() -> None:
    management = StudentManagement()

    student1 = Student(101, "Arun", 85)
    student2 = Student(102, "Priya", 92)

    management.add_student(student1)
    management.add_student(student2)

    management.view_students()

    print("Average Marks:", management.calculate_average())

    result = management.search_student(101)

    if result:
        print("Student Found:", result.name)
    else:
        print("Student Not Found")

if __name__ == "__main__":
    main()
