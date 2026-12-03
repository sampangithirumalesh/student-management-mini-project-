import mysql.connector as sql

class Login:
    def __init__(self):
        self.conn = sql.connect(
            host = 'localhost',
            user = 'root',
            password = 'Laasya@123',
            database = 'user_login'
        )
        self.cursor = self.conn.cursor()

    def user_login(self,username,password):
        query = 'select username from user where username = %s and password_ = %s'
        
        values = (username,password)
        self.cursor.execute(
            query,values
        )
        check = self.cursor.fetchone()

        if check:
            print(f"{username}login sucessfully")
    def add_user(self,username,password):
        query = 'insert into user(username,password_) values(%s,%s)'
        values = (username,password)
        self.cursor.execute(query,values)
        self.conn.commit()
        print("added sucessfully ......")
        print("now login ")
    def add_faculty(self,username,password):
        query = 'insert into faculty_login(f_username,f_password) values(%s,%s)'
        values = (username,password)
        self.cursor.execute(query,values)
        self.conn.commit()
        print("faculty login created")
    def faculty_lo(self,username,password):
        query = 'select username from faculty_login where f_username = %s and f_password = %s'
        values = (username,password)
        self.cursor.execute(query,values)
        check = self.cursor.fetchone()
        if check:
            print("f{username} login sucessfully")
