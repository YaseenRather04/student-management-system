from student import (
    Student,
    add_student,
    delete_student,
    view_all_student,
    search_student,
    get_topper,
    update_marks
)

def main():
    students_list = []
    
    while True:
        print("\n==============================")
        print(" Student Management System")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            add_student(students_list)
        elif choice == "2":
            view_all_student(students_list)
        elif choice == "3":
            search_student(students_list)
        elif choice == "4":
            update_marks(students_list)
        elif choice == "5":
            delete_student(students_list)
        elif choice == "6":
            topper = get_topper(students_list)
            if topper:
                print("---------------------------------")
                print("Topper Details:")
                topper.get_details()
                print("---------------------------------")
            else:
                print("No student records found.")
        elif choice == "7":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid Choice! Please enter a number between 1 and 7.")

if __name__ == "__main__":
    main()