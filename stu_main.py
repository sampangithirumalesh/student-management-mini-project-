from student_manage import Management
from course import Course
from faculty import Faculty
from user_login import Login

while True:
    m = Management()
    course = Course()
    faculty = Faculty()
    login = Login()
    print("\n 1.student" ,
    '\n 2.faculty ',
    '\n 3.course',
    '\n 4.Exit" '
    
    )

    choose = input("Enter the options")

    if choose == '1':
        while True:
            print('\n 1.New admission',
            '\n 2.check the student',
            '\n 3.Student marks',
            '\n 4.Modify',
            '\n 5.user-password create'
            '\n 6.Back -> Home'
            )
            choose = input("Enter option: ")
            if choose == '1':
                stu_id = int(input("Enter the new register : "))
                name = input("Enter the student name : ")
                mobile = input("Enter the mobile number : ")

                if len(mobile) >= 10 and mobile.isdigit() and mobile.startswith(("6","7","8","9")):
                    mobile = mobile
                else:
                    print("Incorrect mobile number ")
                
                emails = input("Enter the email : ")
                if emails.endswith("@gmail.com" or "@email.com"):
                    email = emails
                else:
                    print("invalid email")
                
                m.add_student(stu_id,name,mobile,email)

            elif choose == '2':
                m.student_profile()
            elif choose == '3':
                while True:
                    print("students")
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
                    elif choose =='4':
                        break

            elif choose == '4':
                print("MOdify")
                print("\n 1.update mobile number")
                print(" 2.update name")

                choose = input("Enter options : ")

                if choose == '1':
                    stu_id = input("Enter the student ID : ")
                    mobile = input("Enter the new mobile number : ")
                    m.update_mobile(mobile,stu_id)
                elif choose == '2':
                    stu_id = input("Enter the student ID : ")
                    name = input("Enter the name : ")
                    m.update_name(name,stu_id)

                elif choose == '3':
                    break
            elif choose == '5':
                username = input("Enter name : ")
                password = input("password : ")
                if len(password)>=8:
                    login.add_user(username,password)
            elif choose == '6':
                break
            


    elif choose == '2':
        while True:
            print("\n 1.Add new faculty ")
            print(" 2.View faculty ")
            print(" 3.Faculty")
            print(" 4.user-login-create")
            print(" 5.Exit")
            choose = input("Enter the options : ")

            if choose == '1':
                faculty = int(input("Enter the new register : "))
                name = input("Enter the faculty name : ")
                mobile = input("Enter the mobile number : ")

                if len(mobile) >= 10 and mobile.isdigit() and mobile.startswith(("6","7","8","9")):
                    mobile = mobile
                else:
                    print("Incorrect mobile number ")
                m.faculty(faculty,name,mobile)
            elif choose == '2':
                mobile = input("Enter the mobile number : ")
                faculty.faculty_profile(mobile)

            elif choose == '3':
                m.faculty_profile()

            elif choose == '4':
                username = input("Enter the username : ")
                password = input("Enter create password : ")
                login.add_faculty(username,password)

            
            elif choose == '5':
                break


    elif choose == '3':
        while True:
            print("\n 1. Add New course",
            "\n 2. View course",
            "\n 3. Back -> Home ")

            choose = input("Enter the option")
        
            if choose == '1':
            
                course_id = input("Enter the new_id : ")
                course_name = input("Enter the course name : ")
                course_fee = int(input("Enter the course_fee : "))
                course.add_new_course(course_id,course_name,course_fee)

            elif choose == '2':
                course.view_course()
            
            elif choose == '3':
                break


    elif choose == '4':
        break
    