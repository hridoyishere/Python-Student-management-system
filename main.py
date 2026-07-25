# main.py
from student import Student
from database import Database
from utils import *

class StudentManagementSystem:
    """Main application class"""
    
    def __init__(self):
        self.db = Database()
        self.running = True
    
    def run(self):
        """Main application loop"""
        display_header("STUDENT MANAGEMENT SYSTEM")
        print("Welcome to the Student Management System!\n")
        
        while self.running:
            self.show_menu()
            choice = input("\nEnter your choice: ").strip()
            self.handle_choice(choice)
    
    def show_menu(self):
        """Display main menu"""
        print("\n" + "-"*40)
        print("MAIN MENU")
        print("-"*40)
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. View Statistics")
        print("7. Exit")
        print("-"*40)
    
    def handle_choice(self, choice):
        """Handle user menu choice"""
        menu_actions = {
            '1': self.add_student,
            '2': self.view_all_students,
            '3': self.search_student,
            '4': self.update_student,
            '5': self.delete_student,
            '6': self.view_statistics,
            '7': self.exit_system
        }
        
        action = menu_actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice! Please try again.")
    
    def add_student(self):
        """Add a new student"""
        display_header("ADD NEW STUDENT")
        print("Enter student details (press Enter to skip optional fields):\n")
        
        # Get student ID
        while True:
            student_id = input("Student ID: ").strip()
            if not student_id:
                print("Student ID cannot be empty!")
                continue
            if self.db.get_student_by_id(student_id):
                print("Student ID already exists! Please use a different ID.")
                continue
            break
        
        # Get name
        name = get_input_with_prompt("Name: ")
        
        # Get age
        age = get_input_with_prompt(
            "Age (1-120): ",
            validate_age,
            "Invalid age! Please enter a number between 1 and 120."
        )
        age = int(age)
        
        # Get grade
        grade = get_input_with_prompt(
            "Grade (A+, A, A-, B+, B, B-, C+, C, C-, D, F): ",
            validate_grade,
            "Invalid grade! Please enter a valid grade (e.g., A+, B, C-)."
        )
        
        # Get email (optional)
        email = input("Email (optional): ").strip()
        if email and not validate_email(email):
            print("Invalid email format! Email will not be saved.")
            email = None
        
        # Create and add student
        student = Student(student_id, name, age, grade, email)
        if self.db.add_student(student):
            print(f"\n Student '{name}' added successfully!")
        else:
            print("\n Failed to add student. Please try again.")
    
    def view_all_students(self):
        """View all students"""
        display_header("ALL STUDENTS")
        students = self.db.get_all_students()
        
        if not students:
            print("No students found in the system.")
            return
        
        print(f"Total students: {len(students)}\n")
        print(format_student_table(students))
    
    def search_student(self):
        """Search for students"""
        display_header("SEARCH STUDENTS")
        keyword = input("Enter student ID or name to search: ").strip()
        
        if not keyword:
            print("Search keyword cannot be empty!")
            return
        
        results = self.db.search_students(keyword)
        
        if not results:
            print(f"No students found matching '{keyword}'.")
            return
        
        print(f"\nFound {len(results)} student(s):\n")
        print(format_student_table(results))
    
    def update_student(self):
        """Update student information"""
        display_header("UPDATE STUDENT")
        student_id = input("Enter student ID to update: ").strip()
        
        if not student_id:
            print("Student ID cannot be empty!")
            return
        
        student = self.db.get_student_by_id(student_id)
        if not student:
            print(f"Student with ID '{student_id}' not found!")
            return
        
        print(f"\nCurrent information for {student.name}:")
        print(f"ID: {student.student_id}")
        print(f"Name: {student.name}")
        print(f"Age: {student.age}")
        print(f"Grade: {student.grade}")
        print(f"Email: {student.email or 'N/A'}")
        
        print("\nEnter new values (press Enter to keep current value):")
        
        name = input(f"Name [{student.name}]: ").strip()
        if not name:
            name = student.name
        
        age_input = input(f"Age [{student.age}]: ").strip()
        if age_input:
            if validate_age(age_input):
                age = int(age_input)
            else:
                print("Invalid age! Keeping current age.")
                age = student.age
        else:
            age = student.age
        
        grade = input(f"Grade [{student.grade}]: ").strip()
        if grade:
            if validate_grade(grade):
                pass  # Keep the new grade
            else:
                print("Invalid grade! Keeping current grade.")
                grade = student.grade
        else:
            grade = student.grade
        
        email = input(f"Email [{student.email or 'N/A'}]: ").strip()
        if email and not validate_email(email):
            print("Invalid email format! Keeping current email.")
            email = student.email
        elif not email:
            email = student.email
        
        # Update student
        if self.db.update_student(student_id, name, age, grade, email):
            print(f"\n Student '{name}' updated successfully!")
        else:
            print("\n Failed to update student.")
    
    def delete_student(self):
        """Delete a student"""
        display_header("DELETE STUDENT")
        student_id = input("Enter student ID to delete: ").strip()
        
        if not student_id:
            print("Student ID cannot be empty!")
            return
        
        student = self.db.get_student_by_id(student_id)
        if not student:
            print(f"Student with ID '{student_id}' not found!")
            return
        
        print(f"\nStudent to delete:")
        print(f"ID: {student.student_id}")
        print(f"Name: {student.name}")
        print(f"Age: {student.age}")
        print(f"Grade: {student.grade}")
        
        confirm = input(f"\nAre you sure you want to delete '{student.name}'? (y/n): ").strip().lower()
        
        if confirm == 'y':
            if self.db.delete_student(student_id):
                print(f"\n Student '{student.name}' deleted successfully!")
            else:
                print("\n Failed to delete student.")
        else:
            print("\nDeletion cancelled.")
    
    def view_statistics(self):
        """View system statistics"""
        display_header("SYSTEM STATISTICS")
        
        students = self.db.get_all_students()
        total = len(students)
        
        if total == 0:
            print("No students in the system.")
            return
        
        # Calculate statistics
        ages = [s.age for s in students]
        avg_age = sum(ages) / total
        
        grade_count = {}
        for student in students:
            grade_count[student.grade] = grade_count.get(student.grade, 0) + 1
        
        # Display statistics
        print(f"Total Students: {total}")
        print(f"Average Age: {avg_age:.1f} years")
        print(f"Age Range: {min(ages)} - {max(ages)} years")
        
        print("\nGrade Distribution:")
        for grade, count in sorted(grade_count.items()):
            percentage = (count / total) * 100
            print(f"  {grade}: {count} student(s) ({percentage:.1f}%)")
        
        # Find youngest and oldest
        youngest = min(students, key=lambda s: s.age)
        oldest = max(students, key=lambda s: s.age)
        
        print(f"\nYoungest Student: {youngest.name} ({youngest.age} years)")
        print(f"Oldest Student: {oldest.name} ({oldest.age} years)")
    
    def exit_system(self):
        """Exit the application"""
        display_header("EXIT")
        print("Thank you for using the Student Management System!")
        print("Goodbye!")
        self.running = False

def main():
    """Main entry point"""
    try:
        app = StudentManagementSystem()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please restart the application.")

if __name__ == "__main__":
    main()