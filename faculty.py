from student_manage import Management 
db = Management()

class Faculty:
    def faculty_profile(self,mobile):
        query  = ' select fac_name,fac_mobile,salary,status from faculty where fac_mobile = %s'
        db.cursor.execute(
            query,(
                mobile,
            )
        )
        row = db.cursor.fetchone()

        if row:
            name,mobile,salary,status = row
            print(f"{name:20} {mobile:<15}{salary:<8}{status}")

    def student_marks(self,stu_id,python,my_sql,java):
        query = '''
        insert into stu_marks
        values(%s,%s,%s,%s)
        '''
        db.cursor.execute(
            query,(
                stu_id,python,my_sql,java
            )
        )

        db.con.commit()
        print("sucessfully added marks")

    def view_marks(self):
        query = 'select * from students_marks'

        db.cursor.execute(query)

        row = db.cursor.fetchall()
       # print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage}")

        for stu_id,name,python,sql,java,total,percentage in row:
            print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage}")

    def view_student(self,stu_id):
        query = '''
        select *
        from students_marks
        where marks_id = %s
        '''
        db.cursor.execute(
            query,(
                stu_id,
            )
        )

        row = db.cursor.fetchone()

        stu_id,name,python,sql,java,total,percentage = row
        print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage}")
    def marks_update(self,subject,marks,stu_id):
        query = f'''
        update stu_marks
        set {subject} = %s
        where marks_id = %s
        '''
        db.cursor.execute(
            query,(
                marks,stu_id
            )
        )
        db.con.commit()
        print("added sucessfully")
    def view_ranks(self):

        query = 'select *,rank() over(order by total desc) as Ranks from students_marks'

        db.cursor.execute(query)

        row = db.cursor.fetchall()

        
        for stu_id,name,python,sql,java,total,percentage,ranks in row:
            print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage:<5}{ranks}")

    def top_highest_ranks(self):
        query = '''
        select * from (
        select *,rank() over(order by total desc) as ranks
        from students_marks
        ) as Ranked 
        where ranks <= 3
        '''

        db.cursor.execute(query)

        row = db.cursor.fetchall()

        for stu_id,name,python,sql,java,total,percentage,ranks in row:
            print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage:<5}{ranks}")
    def highest_rank(self):
        query = 'select * from students_marks where total = (select max(total) from students_marks)'
        
        db.cursor.execute(query)

        row = db.cursor.fetchone()

        stu_id,name,python,sql,java,total,percentage = row
        print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage:<8}")
        #print(row)

    def bottom_least(self):
        query = '''select * from (
        select *,rank() over(order by total desc) as ranks
        from students_marks
        ) as Ranked 
        where ranks >= 3
        '''
        db.cursor.execute(query)

        row = db.cursor.fetchall()
        for stu_id,name,python,sql,java,total,percentage,ranks in row:
            print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage:<5}{ranks}")

    def least_rank(self):
        query = '''
        select * from students_marks where total = (
        select min(total) from students_marks
        )
        
        '''
        db.cursor.execute(query)

        row = db.cursor.fetchone()
        stu_id,name,python,sql,java,total,percentage = row
        print(f"{stu_id:<5}{name:<20}{python:<5}{sql:<5}{java:<5}{total:<5}{percentage:<5}")

        






        