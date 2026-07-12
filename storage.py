import json
def save_students(students):
    data = []
    for student in students:
        data.append({
            "name": student.name,
            "id": student.id,
            "age": student.age,
            "course": student.course,
            "marks": student.marks
        })

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

from student import Student
import os

def load_students():
    students = []

    if not os.path.exists("students.json"):
        return students

    with open("students.json", "r") as file:
        data = json.load(file)

    for item in data:
        student = Student(
    item["name"],
    item["id"],
    int(item["age"]),
    item["course"],
    int(item["marks"])
)
        students.append(student)

    return students