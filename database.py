import pymysql
from tkinter import messagebox

def connect_database():
    global mycursor, conn
    try:
        conn = pymysql.connect(
            host='localhost',
            user='root',
            password='0055',
            database='employee_data'
        )
        mycursor = conn.cursor()
    except:
        messagebox.showerror('Error','Please start MySQL server')
        return

    mycursor.execute("""
        CREATE TABLE IF NOT EXISTS data (
            Id VARCHAR(20) PRIMARY KEY,
            Name VARCHAR(50),
            Phone VARCHAR(15),
            Role VARCHAR(50),
            Gender VARCHAR(20),
            Salary DECIMAL(10,2)
        )
    """)
    conn.commit()

def insert(id,name,phone,role,gender,salary):
    mycursor.execute(
        'INSERT INTO data VALUES (%s,%s,%s,%s,%s,%s)',
        (id,name,phone,role,gender,salary)
    )
    conn.commit()

def id_exists(id):
    mycursor.execute('SELECT COUNT(*) FROM data WHERE id=%s', (id,))
    return mycursor.fetchone()[0] > 0

def fetch_employees():
    mycursor.execute('SELECT * FROM data')
    return mycursor.fetchall()

def update(id,name,phone,role,gender,salary):
    mycursor.execute(
        'UPDATE data SET Name=%s, Phone=%s, Role=%s, Gender=%s, Salary=%s WHERE Id=%s',
        (name,phone,role,gender,salary,id)
    )
    conn.commit()

def delete(id):
    mycursor.execute('DELETE FROM data WHERE Id=%s', (id,))
    conn.commit()

def search(option,value):
    query = f"SELECT * FROM data WHERE {option}=%s"
    mycursor.execute(query, (value,))
    return mycursor.fetchall()

def deleteall_records():
    mycursor.execute('TRUNCATE TABLE data')
    conn.commit()

connect_database()
