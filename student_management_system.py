# STUDENT MANAGEMENT SYSTEM
class Student:
    def __init__(self,id,name,age,student_class,marks):
        self.id = id
        self.name = name
        self.age = age
        self.student_class = student_class
        self.marks = marks
    def display(self):
        print(f"ID: {self.id}\nName: {self.name}\nAge: {self.age}\nClass: {self.student_class}\nMarks: {self.marks}\n---------------------")
students = []
while True:
    print(f"=========== STUDENT MANAGEMENT SYSTEM ===========\n1. Add Student\n2. View Students\n3. Search Student\n4. Update Marks\n5. Delete Student\n6. Exit")
    choice = int(input("Enter your choice"))
    if choice not in range(1,7):
        print("Error,wrong choice")
        break

    # Add student
    if choice ==1:
        try:
            student_id = int(input("Enter student ID"))
        except ValueError:
            print("Invalid id ")
            break
        try:
            name = input("Enter student name")
        except ValueError:
            print("Invalid name")
            break
        try:
            age = int(input("Enter student age")) 
        except ValueError:
            print("Invalid age")
            break
        try:
            student_class = int(input("Enter student class"))
        except ValueError:
            print("Invalid class")
            break
        try:
            marks = int(input("Enter studnet marks"))
        except ValueError:
            print("Invalid marks")
            break
        student = Student(student_id, name, age, student_class, marks)
        students.append(student)
        print("Student added successfully!")  


    # View students
    if choice==2:
        if len(students) == 0:
            print("No students found.")
        else:
            for student in students:
                student.display()
    # Search Student
    if choice == 3:
        found = False
        try:
            search_id = int(input("Enter student ID"))
        except ValueError:
            print("Invalid id ")
            continue
        for student in students:
            if student.id == search_id:
                student.display()
                found = True
                break
        if not found:
            print("Student not found")

   # Update Student
    if choice == 4:
        found = False
        try:
            search_id = int(input("Enter student ID"))
        except ValueError:
            print("Invalid id ")
            continue
        for student in students:
            if student.id == search_id:
                print(f"1. Update Name\n2. Update Age\n3. Update Class\n4. Update Marks")
                field = int(input("Enter the field you want to update"))
                if field not in range(1, 5):
                    print("Invalid field")
                    continue
                if field == 1:
                    student.name = input("Enter new name")
                if field ==2:
                    try:
                        student.age = int(input("Enter new age"))
                    except ValueError:
                        print("Invalid age")
                        continue
                if field == 3:
                    try:
                        student.student_class = int(input("Enter student class"))
                    except ValueError:
                        print("Invalid class")
                        continue
                if field == 4:
                    try:
                        student.marks = int(input("Enter studnet marks"))
                    except ValueError:
                        print("Invalid marks")
                        continue
                found = True
                print("Student updated successfully!")
                found = True
                break
        if not found:
            print("Student not found")

    # Delete Student
    if choice == 5:
        found = False

        try:
            delete_id = int(input("Enter student ID to delete: "))
        except ValueError:
            print("Invalid ID")
            continue

        for student in students:
            if student.id == delete_id:
                students.remove(student)
                found = True
                print("Student deleted successfully!")
                break

        if not found:
            print("Student not found")


    # Exit Program
        if choice == 6:
            print("Thank you for using Student Management System!")
        break