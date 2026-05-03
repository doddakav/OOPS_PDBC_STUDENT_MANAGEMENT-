import mysql.connector
class DBConnection:
    db_c=mysql.connector.connect(
        host="localhost",
        user="root",
        password="Vinod@229",
        database="oops_project"
    )
    cursor=db_c.cursor()
    