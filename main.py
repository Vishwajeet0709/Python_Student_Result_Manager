import ast
from pathlib import Path
name = "Student.txt"
path = Path.cwd()
p = path / name

stud = {}

class Student:
    def Load_File(self):
        global stud
        try:
            with open(p, 'r') as fs:
                content = fs.read().strip()
                if content:
                    stud = ast.literal_eval(content)
                else:
                    stud = {}
        except FileNotFoundError:
            stud = {}

    def Add_Student(self):
        try:
            stud_id = int(input("Enter Student Id: "))
            name = input("Please enter student name: ").upper()
            marks = int(input("Please enter student marks: "))

            stud[stud_id] = {'name' : name,'marks' : marks}
            print(f"{name} added successfully")
            self.Write_File(stud)
        except Exception as Error:
            print(f"An error occurd as {Error}")

    def Delete_Student(self):
        stud_id = int(input("Enter student id to delete student: "))

        if stud_id in stud:
            removed = stud.pop(stud_id)
            print(removed)
            self.Write_File(stud)
        else:
            print("Student not found!")

    def View_Student(self):
        self.Read_File()

    def Check_Result(self):
        try:
            stud_id = int(input("Enter student id to check result: "))

            if stud_id in stud:

                if stud[stud_id]['marks'] > 40:
                    print(f"{stud[stud_id]['name']} is PASS!")

                else:
                    print(f"{stud[stud_id]['name']} is FAIL!")

            else:
                print("Student not found!")
        except Exception as Error:
            print(f"An error occurd as {Error}")
    
    def Write_File(self, stud):
        with open(p, 'w') as fs:
            fs.write(str(stud))
            print("FILE UPDATED SUCCESSFULLY")

    def Read_File(self):
        with open(p, 'r') as fs:
                print(fs.read())

print("Wel-Come to Student Result Manager!")

try:
    print("Press 1 for add student")
    print("Press 2 for  view all students")
    print("Press 3 for check result")
    print("Press 4 for delete student")
    print("Press 5 for exit")

    student = Student()
    student.Load_File()

    while True:
        choose = int(input("Enter option which you want to select: "))

        if choose == 1:
            student.Add_Student()

        elif choose == 2:
            student.View_Student()

        elif choose == 3:
            student.Check_Result()

        elif choose == 4:
            student.Delete_Student()

        elif choose == 5:
            print("Thanks for visiting!")
            print("Bye Bye .....")
            break
except Exception as Error:
    print(f"An error occurd as {Error}")