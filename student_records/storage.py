import csv
import json
from pathlib import Path

CSV_FILE = Path("students.csv")
JSON_FILE = Path("students.json")


def save_csv(student):
    file_exists = CSV_FILE.exists()

    with CSV_FILE.open("a", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["student_id", "name", "marks"]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(student.to_dict())


def export_json():
    try:
        with CSV_FILE.open("r", newline="") as file:
            students = list(csv.DictReader(file))

        with JSON_FILE.open("w") as file:
            json.dump(students, file, indent=4)

        print("JSON export successful")

    except FileNotFoundError:
        print("Student CSV file not found")
