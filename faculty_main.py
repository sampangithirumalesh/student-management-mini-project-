from faculty import Faculty
from user_login import Login
login = Login()
i = 1
while i <= 3:
    username = input("Enter username : ")
    password = input("Enter password : ")
    if login.faculty_lo:
        while True:
            print("\n 1.profile")
            print(" 2.Add student marks")
            print(" 3.View Students marks")
            print(" 4.Update marks")
            print(" 5.Ranks")
            print(" 6.Exit")


            choose = input("Enter the options : ")

            faculty = Faculty()
        

            if choose == '1':

                mobile = input("Enter the mobile number : ")

                faculty.faculty_profile(mobile)
            elif choose == '2':
                stu_id = input("Enter the student ID : ")
                python = input("Enter the Python marks : ")
                sql = input("Enter the Sql marks : ")
                java = input("Enter the Java marks : ")

                faculty.student_marks(stu_id,python,sql,java)
            elif choose == '3':
                print("\n1. view all students")
                print("\n2. view students")

                choose = input("choose the options : ")
                if choose == '1':
                    print("All students")

                    faculty.view_marks()
                elif choose == '2':
                    stu_id = input("Enter the student ID : ")
                    faculty.view_student(stu_id)
            elif choose == '4':
                print("update marks-")
                stu_id = input("Enter the student ID : ")
                subject = input("Enter the subject : ")
                marks = input("Enter the marks : ")
                faculty.marks_update(subject,marks,stu_id)

            elif choose == '5':

                print("\n 1.View Ranks")
                print(" 2.Highest Rank")
                print(" 3.Least Rank")
                print(" 4.back -> Home")

                choose = input("Enter option :- ")

                if choose == '1':
                    faculty.view_ranks()
                elif choose == '2':
                    print("\n 1.Highest Rank")
                    print(" 2.Check Top Rank")
                    choose = input("Enter options : ")
                    if choose == '1':
                        faculty.highest_rank()
                    elif choose == '2':
                        faculty.top_highest_ranks()
                elif choose == '3':
                    print("\n 1.Least Rank")
                    print(" 2.Check least ")
                    choose = input("Enter option : ")

                    if choose == '1':
                        faculty.least_rank()
                    elif choose == '2':
                        faculty.bottom_least()
            elif choose == '6':
                break    
    else:
        print("incorrect")
    i += 1