import mysql.connector
class employeeeeee2:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="employeedb",
            port=3306

        )

        self.cur=self.conn.cursor()
        print("connection established")

    def fetch_data(self):
        self.cur.execute("select * from employee")
        for row in self.cur.fetchall():
            print(row)

    def insert_data(self,id,name,position):
        self.cur.execute(f"insert into employee(id,name,position) values({id},'{name}', '{position}')")
        self.conn.commit()
        print("data inserted successfully")

    def delete_data(self,id):
        self.cur.execute(f"delete from employee where id={id}")
        self.conn.commit()
        print("data deleted successfully")

    def close_connection2(self):
        self.conn.close()
        print("connection closed completely")


# //////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


