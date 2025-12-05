
from students.studentsrvice import  register_student, students
from courses.courseserrvice import register_course, courses
from results.resultservice import add_result, results
from gradereports.gradereport import calculate_gpa


students=[]
courses=[]
results=[]



def menu():
    while True:
        print("\n===== GPA SYSTEM =====")
        print("1. Students")
        print("2. Courses")
        print("3. Results")
        print("4. Grade Report")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            register_student()
        elif choice == "2":
            register_course()
        elif choice == "3":
            add_result()
        elif choice == "4":
            calculate_gpa()
        elif choice == "5":
            break

menu()