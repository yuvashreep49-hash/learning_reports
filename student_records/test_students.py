from students import Student

def test_student_creation():
    student = Student(101, "Arun", 85)

    assert student.student_id == 101
    assert student.name == "Arun"
    assert student.marks == 85


def test_student_dictionary():
    student = Student(102, "Priya", 90)

    result = student.to_dict()

    assert result["name"] == "Priya"
    assert result["marks"] == 90
