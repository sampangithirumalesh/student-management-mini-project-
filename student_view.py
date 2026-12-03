from student_manage import Management
from faculty import Faculty
from user_login import Login
m = Management()
faculty = Faculty()
login = Login()
i = 1
while i <= 3:
    user = input("username : ")
    password = input("password : ")
    if login.user_login(user,password):
        while True:
            print("="*5,'Sai Sree Laasya','='*5)
            print("*"*5,"Student View","*"*5)
            print("\n 1.profile")
            print(" 2.Faculty")
            print(" 3.Marks")
            print(" 4.Exit")

            choose = input("Enter the options : ")

            if choose == '1':
                stu_id = input("Enter your ID : ")
                m.view_profile_student(stu_id)
            elif choose == '2':
                m.faculty_profile()
            elif choose == '3':
                stu_id = input("Enter your ID : ")
                faculty.view_student(stu_id)
            elif choose == '4':
                break
    
    i += 1
    print("user login")

    
    

