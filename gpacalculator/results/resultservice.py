

from courses.courseserrvice import courses

results = [ ]

def add_result():
    sid = input("Student ID: ")
    code = input("Course Code: ")
    g = input("Letter Grade: ")
    results.append({"id": sid, "code": code, "grade": g})
    print("Result saved")
    print(results)