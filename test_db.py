import mysql.connector

mycon = mysql.connector.connect(
    host='localhost',
    user='root',
    passwd='12345',
    database='proj'
)

if mycon.is_connected():
    print("Connection successful")
else:
    print("Connection failed")