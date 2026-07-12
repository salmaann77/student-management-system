class Student :
    def __init__(self,name,id,age,course,marks):
        self.name=name
        self.id=id
        self.age=age
        self.course=course
        self.marks=marks
   
    def display(self):
        print(f"Name   : {self.name}")
        print(f"ID     : {self.id}")
        print(f"Age    : {self.age}")
        print(f"Course : {self.course}")
        print(f"Marks  : {self.marks}")
    