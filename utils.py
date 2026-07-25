# utils.py
import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    if not email:
        return True  # Email is optional
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_age(age):
    """Validate age (must be between 1 and 120)"""
    try:
        age = int(age)
        return 1 <= age <= 120
    except ValueError:
        return False

def validate_grade(grade):
    """Validate grade (A+, A, A-, B+, B, B-, C+, C, C-, D, F)"""
    valid_grades = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D', 'F']
    return grade in valid_grades

def get_current_timestamp():
    """Get current timestamp as string"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def display_header(title):
    """Display a formatted header"""
    print("\n" + "="*50)
    print(f"  {title}")
    print("="*50)

def get_input_with_prompt(prompt, validation_func=None, error_message="Invalid input!"):
    """Get user input with validation"""
    while True:
        value = input(prompt).strip()
        if not value:
            print("Input cannot be empty!")
            continue
        if validation_func and not validation_func(value):
            print(error_message)
            continue
        return value

def format_student_table(students):
    """Format student list as a table"""
    if not students:
        return "No students found."
    
    # Find maximum widths for each column
    headers = ["ID", "Name", "Age", "Grade", "Email"]
    id_width = max(len(str(s.student_id)) for s in students)
    name_width = max(len(s.name) for s in students)
    email_width = max(len(s.email or "N/A") for s in students)
    
    # Ensure minimum widths
    id_width = max(id_width, len(headers[0]) + 2)
    name_width = max(name_width, len(headers[1]) + 2)
    email_width = max(email_width, len(headers[4]) + 2)
    
    # Create header
    table = "─" * (id_width + name_width + 6 + 7 + email_width + 15) + "\n"
    table += f"| {'ID':<{id_width}} | {'Name':<{name_width}} | {'Age':^4} | {'Grade':^5} | {'Email':<{email_width}} |\n"
    table += "─" * (id_width + name_width + 6 + 7 + email_width + 15) + "\n"
    
    # Add student rows
    for student in students:
        email = student.email or "N/A"
        table += f"| {student.student_id:<{id_width}} | {student.name:<{name_width}} | {student.age:^4} | {student.grade:^5} | {email:<{email_width}} |\n"
    
    table += "─" * (id_width + name_width + 6 + 7 + email_width + 15)
    return table