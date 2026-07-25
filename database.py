# database.py
import json
import os
from student import Student

class Database:
    """Class to handle JSON database operations"""
    
    def __init__(self, filename='students.json'):
        self.filename = filename
        self.students = []
        self.load_data()
    
    def load_data(self):
        """Load student data from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as file:
                    data = json.load(file)
                    self.students = [Student.from_dict(student) for student in data]
            except (json.JSONDecodeError, FileNotFoundError):
                self.students = []
        else:
            self.students = []
    
    def save_data(self):
        """Save student data to JSON file"""
        with open(self.filename, 'w') as file:
            json.dump([student.to_dict() for student in self.students], file, indent=4)
    
    def add_student(self, student):
        """Add a new student"""
        # Check if student ID already exists
        if any(s.student_id == student.student_id for s in self.students):
            return False
        self.students.append(student)
        self.save_data()
        return True
    
    def get_all_students(self):
        """Get all students"""
        return self.students
    
    def get_student_by_id(self, student_id):
        """Get student by ID"""
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
    
    def update_student(self, student_id, name=None, age=None, grade=None, email=None):
        """Update student information"""
        student = self.get_student_by_id(student_id)
        if student:
            student.update(name, age, grade, email)
            self.save_data()
            return True
        return False
    
    def delete_student(self, student_id):
        """Delete student by ID"""
        student = self.get_student_by_id(student_id)
        if student:
            self.students.remove(student)
            self.save_data()
            return True
        return False
    
    def search_students(self, keyword):
        """Search students by name or ID"""
        keyword = keyword.lower()
        results = []
        for student in self.students:
            if (keyword in student.name.lower() or 
                keyword in student.student_id.lower()):
                results.append(student)
        return results
    
    def get_students_count(self):
        """Get total number of students"""
        return len(self.students)