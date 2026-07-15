class Student:

    # Constructor (Creates the object student)
    def __init__(self, name, roll_number, marks):

        self.name = name
        self.roll_number = roll_number

        # Validating marks before adding
        if self.validate_marks(marks):
            self.marks = marks
        else:
            raise ValueError

    # Marks validator
    @staticmethod
    def validate_marks(marks):
        return 0 <= marks <= 100

    # Shows all details of student
    def get_details(self):
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Marks: {self.marks}")
        print(f"Grade: {self.get_grade()}")

    # Returns the grade on the bases of marks
    def get_grade(self):
        if 90 <= self.marks <= 100:
            return "A+"

        elif 80 <= self.marks <= 89:
            return "A"
        
        elif 70 <= self.marks <= 79:
            return "B"

        elif 60 <= self.marks <= 69:
            return "C"

        elif 40 <= self.marks <= 59:
            return "D"
        
        else:
            return "Fail"


# Adds student object to the list
def add_student(student_list):

    print("Adding Student")

    name = input("Enter Name: ")
    roll_no = input("Enter Roll Number: ")

    for student in student_list:
        if student.roll_number == roll_no:
            print("Student with Same roll number already exists!!")
            return

    try:
        marks = int(input("Enter Marks: "))
        student = Student(name, roll_no, marks)
        student_list.append(student)
    except ValueError:
        print("Error: Marks must be an integer between 0 and 100")


# Deletes student from the list
def delete_student(students_list):

    print("Removing Student")

    roll_no = input("Enter Student's Roll Number: ")

    for student in students_list:
        if student.roll_number == roll_no:
            students_list.remove(student)
            print("Student Deleted Successfully")
            return student

    print("Student Not Found")


# Displays the details of all the students in the list
def view_all_student(student_list):

    for student in student_list:
        print("-------------------------------------------------------")

        print(f"Roll Number: {student.roll_number}")
        print(f"Name: {student.name}")
        print(f"Marks: {student.marks}")
        print(f"Grade: {student.get_grade()}")

        print("-------------------------------------------------------")


# search student on the basis of roll number
def search_student(student_list):

    roll_no = input("Enter Roll no you want to find: ")

    for student in student_list:
        if student.roll_number == roll_no:
            print("Student found!!!")
            student.get_details()
            return

    print("Student Not Found")

def get_topper(student_list):

    if not student_list:
        return None
        
    return max(student_list, key=lambda student: student.marks)


# Marks updating
def update_marks(student_list):
    print("Updating Marks")
    roll_no = input("Enter Student's Roll Number: ").strip()

    for student in student_list:
        if student.roll_number == roll_no:
            try:
                new_marks = int(input("Enter new Marks: "))
                if 0 <= new_marks <= 100:
                    student.marks = new_marks
                    print("---- Marks Updated Successfully")
                else:
                    print("Error: Marks must be between 0 and 100")
            except ValueError:
                print("Error: Marks must be an integer")
            return

    print("Student Not Found")



