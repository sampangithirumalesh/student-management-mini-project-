import mysql.connector as sql
class Management:
    def __init__(self):
        self.con = sql.connect(
            host = 'localhost',
            user = 'root',
            password = 'Laasya@123',
            database = 'laasya'
        )
        self.cursor = self.con.cursor()

    def add_student(self,stu_id,name,mobile,email):
        query = '''
        insert into student 
        values(%s,%s,%s,%s)
        '''
        self.cursor.execute(
            query,(
                stu_id,name,mobile,email
                )
        )
        print("added sucessfully ...")
        sel.con.commit()

    def student_profile(self):
        self.cursor.execute(
            "select * from student"
        )

        row = self.cursor.fetchall()

        for stu_id,name,mobile,email in row:
            print(f"{stu_id:<10}{name:<25}{mobile:<13}{email}") 

    def faculty(self,fac_id,name,mobile):
        query = '''
        insert into faculty 
        values(%s,%s,%s)
        '''
        self.cursor.execute(
            query,(
                fac_id,
                name,
                mobile
            )
        )
        self.con.commit()

        print("add sucessfully ")
    def faculty_profile(self):
        query = 'select fac_name,fac_mobile from faculty'
        self.cursor.execute(query)

        row = self.cursor.fetchall()

        for name,mobile in row:
            print(f"{name:<25} :{mobile}")

    def update_mobile(self,mobile,stu_id):
        query = '''
        update student
        set stu_mobile = %s
        where stu_id = %s
        '''
        self.cursor.execute(
            query,(
                mobile,
                stu_id
            )
        )

        self.con.commit()

        print("update mobile number .")

    def update_name(self,name,stu_id):
        query = '''
        update student
        set stu_name = %s
        where stu_id = %s
        '''
        self.cursor.execute(
            query,(
                name,stu_id
            )
        )
        self.con.commit()
        print("Added sucessfully")
    def view_profile_student(self,stu_id):
        query = ' select * from student where stu_id = %s'

        self.cursor.execute(query,(stu_id,))

        row = self.cursor.fetchone()
        print(row)
