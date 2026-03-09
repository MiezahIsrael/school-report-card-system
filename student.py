from database import add_student

def register_student():
    print("\n--- Register Student ---")
    name = input("Enter Student Name: ")
    student_id = input("Enter Student ID: ")
    add_student(student_id, name)
    print(f"Student {name} ({student_id}) registered successfully!")