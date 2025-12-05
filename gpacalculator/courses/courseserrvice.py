
courses = [ ]

def register_course():
    code = input("Course Code: ")
    title = input("Course Title: ")
    credit = int(input("Credit Hour: "))
    courses.append({"code": code, "title": title, "credit": credit})
    print("Course registered")
    print(courses)