import mysql.connector as mc

class connector:
    def __init__(self) -> None:
        self.conn=mc.connect(user='root',password='root',database='hotel')
        self.curser=self.conn.cursor()
    
    def insertion_data(self,firstname,lastname,Address,email,username,phon,password,):

        qry=f"""call Employees_sp_insertion('{firstname}', '{lastname}', '{Address}', '{email}', '{username}', '{phon}', "{password}");"""
        self.curser.execute(qry)

    def checking_validations(self,username):
        qry=f"call check_username('{username}');"
        self.curser.execute(qry)
        return self.curser.fetchone()
    
