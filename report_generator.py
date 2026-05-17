name =input("Enter your name: ")
backend_grades=int(input("Enter your backend grades: ")  )
frontend_grades=int(input("Enter your frontend grades: "))
design_grades=int(input("Enter your design grades: ")  )


def student_average(backend_grades, frontend_grades, design_grades):
    calculate =round(((backend_grades + frontend_grades + design_grades)/ 3),2)
    return calculate 
    
   
def student_grade(student_average):
    grade =student_average(backend_grades, frontend_grades, design_grades)
    if grade >80:
        return("A")
    elif grade >=70:
        return ("B")
    elif grade >=60:
        return("c")
    elif grade >=50:
        return("D")
    else:
        return("E")


def student_report(name,backend_grades, frontend_grades, design_grades,student_average,student_grade):
    report={
        "name": name,
        "backend": backend_grades,
        "frontend": frontend_grades,
        "design": design_grades,
        "average": student_average(backend_grades, frontend_grades, design_grades),
        "grade": student_grade(student_average)
            }
    return report
print(student_report(name,backend_grades, frontend_grades, design_grades,student_average,student_grade))