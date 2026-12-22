import json
from student import Student

class StudentManager:
    def __init__(self):
        self.students = []
        
    def save_students(self):
        with open("students.json", "w") as file:
            json.dump([student.__dict__ for student in self.students], file,indent=4)
        print("\nStudents saved to students.json.")
        
    def add_student(self, student):
        if student.validate_marks():
            if any(s.student_id == student.student_id for s in self.students):
                print("Student ID already exists. Cannot add student.")
                return
            self.students.append(student)
            print("Student added successfully.")
        else:
            print("Invalid marks.")

    def view_students(self):
        if not self.students:
            print("\nNo students available.")
            return  
        
        for student in self.students:
            student.display_info()
            print()
            
    def search_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student.display_info()
        print("\nStudent not found.")
        
    def update_student(self, student_id, new_name, new_age):
        for student in self.students:
            if student.student_id == student_id:
                student.name = new_name
                student.age = new_age
                print("\nStudent information updated successfully.")
                return
        print("\nStudent not found.")
        
    def delete_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("\nStudent deleted successfully.")
                return
        print("\nStudent not found.")
        
    def find_top_student(self):
        if not self.students:
            print("\nNo students available.")
            return
        top_student = max(self.students, key=lambda student: student.calculate_average())
        print("\nTop Student:")
        top_student.display_info()
        
    def load_students(self):
        try:
            with open("students.json", "r") as file:
                students_data = json.load(file)
                self.students = [Student(**data) for data in students_data]
            print("\nStudents loaded from students.json.")
        except FileNotFoundError:
            print("\nNo saved student data found.")