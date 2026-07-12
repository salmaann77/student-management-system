from storage import save_students
from validation import get_valid_name,get_valid_age,get_valid_course,get_valid_marks,get_valid_id
from student import Student
def add_student(students):
    
    
    name = get_valid_name()
    id = get_valid_id(students)
    age = get_valid_age()
    course = get_valid_course()
    marks = get_valid_marks()
    

    new_student = Student(name, id, age, course, marks)

    students.append(new_student)
    save_students(students)

    print("Student added successfully!")

def view_student(students):
    if len(students) == 0:
        print("No students found.")
    else:
        print("\n----- Student List -----")
        for student in students:
            student.display()
            print("------------------------") 

def search_student(students):

    if len(students) == 0:
        print("❌ No students found.")
        return

    print("\nSearch Student By")
    print("1. ID")
    print("2. Name")

    choice = input("Enter your choice: ")

    found = False

    if choice == "1":

        search_id = input("Enter the ID: ")

        for student in students:
            if student.id == search_id:
                print("\n✅ Student Found!")
                student.display()
                found = True
                break

    elif choice == "2":

        search_name = input("Enter the Name: ").strip().lower()

        for student in students:
            if student.name.lower() == search_name:
                print("\n✅ Student Found!")
                student.display()
                found = True
                break

    else:
        print("❌ Invalid Choice.")
        return

    if not found:
        print("❌ Student not found.")

def update_student(students):
    update_id = input("Enter the ID of the student to update: ")

    found = False

    for student in students:
        if student.id == update_id:
            found = True

            student.name = get_valid_name()
            student.age = get_valid_age()
            student.course = get_valid_course()
            student.marks = get_valid_marks()

            save_students(students)

            print("✅ Student updated successfully!")
            break

    if found == False:
        print("❌ Student not found.")


        

def delete_student(students):
    delete_id = input("Enter the ID to delete: ")

    for student in students:

        if student.id == delete_id:

            confirm = input("Are you sure you want to delete this student? (y/n): ").lower()

            if confirm == "y":
                students.remove(student)
                save_students(students)
                print("✅ Student deleted successfully!")

            else:
                print("Deletion cancelled.")

            return

    print("❌ Student not found.") 

def student_statistics(students):

    if len(students) == 0:
        print("❌ No students found.")
        return

    total_students = len(students)
    total_marks = 0
    highest_marks = students[0].marks
    lowest_marks = students[0].marks

    for student in students:

        total_marks += student.marks

        if student.marks > highest_marks:
            highest_marks = student.marks

        if student.marks < lowest_marks:
            lowest_marks = student.marks

    average_marks = total_marks / total_students

    print("\n========== Student Statistics ==========")
    print("Total Students :", total_students)
    print("Highest Marks  :", highest_marks)
    print("Lowest Marks   :", lowest_marks)
    print("Average Marks  :", round(average_marks, 2))
    print("========================================")

def sort_students(students):

    if len(students) == 0:
        print("❌ No students found.")
        return

    print("\nSort Students By")
    print("1. Name (A-Z)")
    print("2. Marks (Highest First)")
    print("3. Age (Lowest First)")

    choice = input("Enter your choice: ")

    if choice == "1":

        sorted_students = sorted(students, key=lambda student: student.name.lower())

    elif choice == "2":

        sorted_students = sorted(
            students,
            key=lambda student: student.marks,
            reverse=True
        )

    elif choice == "3":

        sorted_students = sorted(
            students,
            key=lambda student: student.age
        )

    else:
        print("❌ Invalid Choice.")
        return

    print("\n----- Sorted Students -----")

    for student in sorted_students:
        student.display()
        print("--------------------------")