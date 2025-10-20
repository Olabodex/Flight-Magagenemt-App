import sqlite3
con=sqlite3.connect("Airline.db")
cur=con.cursor()
cur.execute('''create table if not exists users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullName VARCHAR(20) UniQUE NOT NULL,
            userRole VARCHAR(20) NOT NULL,
            userName VARCHAR(20) UniQUE NOT NULL,
            password VARCHAR(20) UniQUE NOT NULL,
            remark VARCHAR(50) UniQUE NOT NULL
            )
            ''')

cur.execute('''create table if not exists flights(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            flight_number VARCHAR(20) UniQUE NOT NULL,
            origin VARCHAR(20) UniQUE NOT NULL,
            depature_time VARCHAR(20) UniQUE NOT NULL,
            arrival_time VARCHAR(20) UniQUE NOT NULL,
            destination VARCHAR(20) UniQUE NOT NULL
            )
            ''')

cur.execute('''create table if not exists passengers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(20) NOT NULL,
            age INTEGER NOT NULL,
            gender VARCHAR(10) UniQUE NOT NULL,
            passport_no VARCHAR(20) NOT NULL,
            contact_no VARCHAR(15) NOT NULL
            )
''')