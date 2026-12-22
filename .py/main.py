import os
from student import Student
from student_manager import StudentManager

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def press_enter_to_continue():
    input("\nPress Enter to continue...")
    
def main():
    manager = StudentManager()
    manager.load_students()

    while True:
        clear_screen()
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Find Top Student")
        print("7. Save Students")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_id = input("Enter Student ID: ")
            name = input("Enter Name: ")
            try:
                age = int(input("Enter Age: "))
            except ValueError:
                print("Invalid age. Please enter a valid number.")
                press_enter_to_continue()
                continue
            try:
                marks = list(map(int, input("Enter Marks (comma-separated): ").split(",")))
            except ValueError:
                print("Invalid marks. Please enter comma-separated numbers.")
                press_enter_to_continue()
                continue
            student = Student(student_id, name, age, marks)
            manager.add_student(student)
            press_enter_to_continue()

        elif choice == "2":
            clear_screen()
            manager.view_students()
            press_enter_to_continue()

        elif choice == "3":
            student_id = input("Enter Student ID to search: ")
            manager.search_student(student_id)
            press_enter_to_continue()

        elif choice == "4":
            student_id = input("Enter Student ID to update: ")
            new_name = input("Enter new name: ")
            try:
                new_age = int(input("Enter new age: "))
            except ValueError:
                print("Invalid age. Please enter a valid number.")
                press_enter_to_continue()
                continue
            manager.update_student(student_id, new_name, new_age)
            press_enter_to_continue()

        elif choice == "5":
            student_id = input("Enter Student ID to delete: ")
            manager.delete_student(student_id)
            press_enter_to_continue()

        elif choice == "6":
            manager.find_top_student()
            press_enter_to_continue()

        elif choice == "7":
            manager.save_students()
            press_enter_to_continue()

        elif choice == "8":
            manager.save_students()
            print("Exiting...")
            break
        
        else:
            print("Invalid choice. Please try again.")
            press_enter_to_continue()

if __name__ == "__main__":
    main()