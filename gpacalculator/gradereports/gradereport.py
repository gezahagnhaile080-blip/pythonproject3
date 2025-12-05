
from courses.courseserrvice import courses
from results.resultservice import results

grade_map = {
    "A": 4.0,
    "A-": 3.75,
    "B+": 3.5,
    "B": 3.0,
    "C+": 2.5,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0
}

def calculate_gpa():
    sid = input("Enter student ID: ")
    total_credit = 0
    total_point = 0

    for r in results:
        if r["id"] == sid:
            c = next((x for x in courses if x["code"] == r["code"]), None)
            if c:
                cr = c["credit"]
                gp = grade_map.get(r["grade"], 0)
                total_credit += cr
                total_point += cr * gp

    if total_credit == 0:
        print("No results found")
        return

    gpa = total_point / total_credit
    print("Total Credit:", total_credit)
    print("GPA:", round(gpa, 2))