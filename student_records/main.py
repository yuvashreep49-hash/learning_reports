from students import Student
from storage import save_csv, export_json

def main():
    try:
        student_id = int(input("Enter student ID: "))
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))

        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100")

        student = Student(student_id, name, marks)

        save_csv(student)

        print("Student record saved successfully")

        export_json()

    except ValueError as error:
        print("Invalid input:", error)

    except OSError as error:
        print("File operation failed:", error)


if __name__ == "__main__":
    main()
