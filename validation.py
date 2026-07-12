def get_valid_name():
    while True:
        name = input("Enter the Name: ")

        if name.strip() == "":
            print("❌ Please enter a valid name.")
        else:
            return name
        
def get_valid_age():
    while True:
        try:
            age = int(input("Enter the Age: "))

            if age < 1 or age > 120:
                print("❌ Age must be between 1 and 120.")
            else:
                return age

        except ValueError:
            print("❌ Please enter numbers only.")

def get_valid_course():
    while True:
        course = input("Enter the Course: ")

        if course.strip() == "":
            print("❌ Please enter a valid course.")
        else:
            return course

def get_valid_marks ():
    while True:
        try:
            marks = int(input("Enter the Marks: "))

            if marks < 0 or marks > 100:
                print("❌ Marks must be between 0 and 100.")
            else:
                return marks

        except ValueError:
            print("❌ Please enter numbers only.")

def get_valid_id(students):
    
    while True:
        id = input("Enter the ID: ").strip()

        # Check if ID is empty
        if id == "":
            print("❌ Please enter a valid ID.")
            continue

        # Assume the ID is unique
        found = False

        # Check every student
        for student in students:
            if student.id == id:
                print("❌ ID already exists.")
                found = True
                break

        # If no duplicate was found, return the ID
        if found == False:
            return id