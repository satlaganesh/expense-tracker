#studetnt uses to monitor his educational profile like profile,marks,tech stak
def main_menu():
    print("\n--- Student Utility app ---")
    print("1.student_profile")
    print("2.marks_analyzer")
    print("3.mini_calcy")
    print("4.tech_stack")

    choice=input('enter any one your choice(1-5):')
    if choice == "1":
        print("student_profile")
        student_profile()
    elif choice == "2":
        print("marks")
        marks_analyzer()
    elif choice == "3":
        print("calculations")
        mini_calcy()
    elif choice == "4":
        print("skill_enchancement")
        tech_stack()
    elif choice == "5":
        print("Thank you.Exiting app")
    else:
        print("invalid choice")
        
def student_profile():
    name=input("enter your name:")
    age=int(input("enter your age:"))
    course=input("enter your course:")
    branch=input('enter your branch:')
    print("Name of the student: "+name)
    print("Age: "+str(age))
    print("student registed in: "+course)
    print("department: "+branch)

def marks_analyzer():
    marks=[]
    marks.append(int(input('enter score in maths:')))
    marks.append(int(input('enter score in physics:')))
    marks.append(int(input('enter score in chemistry:')))
    marks.append(int(input('enter score in eng_graphics:')))
    marks.append(int(input('enter score in beee:')))
    print(marks)
    total_marks=sum(marks)
    average=total_marks//5
    highest=max(marks)
    lowest=min(marks)
    print("Total: "+str(total_marks))
    print("Average marks: "+str(average))
    print("Highest score: "+str(highest))
    print("lowest score: "+str(lowest))

def mini_calcy():
    #to calcualte desired score or small mathametical calculations
    num1=int(input())
    num2=int(input())
    operations=input("choose one +,-,*,/: ")
    if operations == "+":
        print(num1+num2)
    elif operations  == "-":
        print(num1-num2)
    elif operations == "*":
        print(num1*num2)
    elif operations == "/":
        if num2==0:
            print("invalid")
        else:
            print(num1/num2)
    else:
        print("invalid data")
    
def tech_stack():
    available_mini_courses=[("java"),("c"),("python"),("c++")]
    print(available_mini_courses)
    student_preference=input("enter the course: ")
    print('course alloted:'+ student_preference)
main_menu()