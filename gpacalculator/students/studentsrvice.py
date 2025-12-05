
students = []

def register_student():
    student_id = input("Student ID: ")
    name = input("Student Name: ")
    students.append({"id": student_id, "name": name})
    print("Student registered")
    print(students)