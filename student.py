# student.py
class Student:
    """Class to represent a student"""
    
    def __init__(self, student_id, name, age, grade, email=None):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade
        self.email = email
    
    def to_dict(self):
        """Convert student object to dictionary for JSON storage"""
        return {
            'student_id': self.student_id,
            'name': self.name,
            'age': self.age,
            'grade': self.grade,
            'email': self.email
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create student object from dictionary"""
        return cls(
            data['student_id'],
            data['name'],
            data['age'],
            data['grade'],
            data.get('email')
        )
    
    def __str__(self):
        """String representation of student"""
        return f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Grade: {self.grade}, Email: {self.email or 'N/A'}"
    
    def update(self, name=None, age=None, grade=None, email=None):
        """Update student information"""
        if name:
            self.name = name
        if age:
            self.age = age
        if grade:
            self.grade = grade
        if email is not None:
            self.email = email
        return True