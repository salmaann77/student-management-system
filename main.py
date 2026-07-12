from operations import add_student
from operations import view_student
from operations import search_student
from operations import update_student
from operations import delete_student
from storage import save_students,load_students
from student import Student
from operations import student_statistics
from operations import sort_students

students = load_students()

def show_menu():
    print("\n" + "=" * 45)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Student Statistics")
    print("7. Sort Students")
    print("8. Exit")
    print("=" * 45)
            

while True:
    show_menu()

    choice = input("Enter your choice: ")
    print("You entered:", choice)

    if choice == "1":
        print("You selected 1")
        add_student(students)

    elif choice == "2":
        print("You selected 2")
        view_student(students)

    elif choice == "3":
         search_student(students)
         

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        delete_student(students)
        

    elif choice == "6":
         student_statistics(students)

    elif choice == "7":
        sort_students(students)

    elif choice == "8":
        print("Thank you!")
        break
    else:
        print("❌ Invalid Choice!")


               










