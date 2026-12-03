from student_manage import Management 

db = Management()

class Course:
    def add_new_course(self,course_id,course_name,course_fee):
        query = '''
        insert into course 
        values
        (%s,%s,%s)
        '''

        db.cursor.execute(
            query,(
                course_id,
                course_name,
                course_fee
            )
        )

        db.con.commit()


    def view_course(self):
        query = '''
        select 
        course_name,
        course_fee
        from
        course
        '''
        db.cursor.execute(query)

        row = db.cursor.fetchall()

        for name,fee in row:
            print(f"{name:<20}:  {fee:>5}")


