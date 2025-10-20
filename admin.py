import tkinter as tk
import databaseconnect
from PIL import Image, ImageTk
from tkinter import messagebox as msg
import sqlite3
from tkinter import ttk
import subprocess

master=tk.Tk()
master.title("Admin Dashboard")
master.geometry("1000x1000+300+0")
master.configure(background="#141444")
master.resizable(0,0)

def Front_Desk():
    subprocess.Popen(["python", "office.py"])


def fetch_data():
    con=sqlite3.connect("Airline.db")
    cur=con.cursor()
    cur.execute('''SELECT * from flights
                ''')
    rows= cur.fetchall()
    con.close()
    return rows

def display_data():
    for row in fetch_data():
        tree.insert("", tk.END, value = row)



def fetch_passengers():
    con=sqlite3.connect("Airline.db")
    cur=con.cursor()
    cur.execute('''SELECT * from passengers
                ''')
    row_passengers= cur.fetchall()
    con.close()
    return row_passengers

def display_passengers():
    for row_passengers in fetch_passengers():
        tree_passenger.insert("", tk.END, value = row_passengers)


def Add():
    flight_number=entry1.get()
    origin=entry2.get()
    depature_time=entry3.get()
    arrival_time=entry4.get()
    destination=entry5.get()

    if flight_number == "" or origin == "" or depature_time == "" or destination == "":
        msg.showinfo("PROMPT", "EMPTY RECOED IS NOT ALLOWED, PLEASE FILL THE FORM")
    elif flight_number and origin and depature_time and arrival_time and destination:
        con=sqlite3.connect("Airline.db")
        cur=con.cursor()
        cur.execute(''' INSERT INTO flights(
                    flight_number,origin,depature_time,arrival_time,destination
                    )
                    VALUES(?,?,?,?,?)''',(flight_number,origin,depature_time,arrival_time,destination))
        msg.showinfo("ALERT", "RECORD SENT SUCCESSFULY TO FLIGHT TABLE")
        con.commit()
        con.close()
        entry1.delete(0, tk.END)
        entry2.delete(0, tk.END)
        entry3.delete(0, tk.END)
        entry4.delete(0, tk.END)
        entry5.delete(0, tk.END)

def search():
    flight_number=entry1.get()

    if flight_number:
        con=sqlite3.connect("Airline.db")
        cur=con.cursor()
        cur.execute('''select flight_number,origin,depature_time,arrival_time,destination from flights where flight_number=?
                ''',(flight_number,))
        
        result=cur.fetchone()
        con.close()

    if result:
        entry2.insert(0, result[1])
        entry3.insert(0, result[2])
        entry4.insert(0, result[3])
        entry5.insert(0, result[4])

    else:
        msg.showerror("Prompt, Record does not exist in flight table")
        entry1.delete(0, tk.END)
        entry2.delete(0, tk.END)
        entry3.delete(0, tk.END)
        entry4.delete(0, tk.END)
        entry5.delete(0, tk.END)

def update():
    flight_number=entry1.get()
    origin=entry2.get()
    depature_time=entry3.get()
    arrival_time=entry4.get()
    destination=entry5.get()

    if flight_number and origin and depature_time and arrival_time and destination:
        con=sqlite3.connect("Airline.db")
        cur=con.cursor()
        cur.execute('''
            UPDATE flights 
            SET origin=?, depature_time=?, arrival_time=?, destination=? 
            WHERE flight_number=?''',
            (origin, depature_time, arrival_time, destination, flight_number)
        )
        con.commit()
        con.close()
        if cur.rowcount >0:
            msg.showinfo("ALERT!, RECORD UPDATED SUCCESSFULLY")
        else:
            msg.showinfo("PROMPT, RECORD IS NOT FOUND")
    else:
            msg.showinfo("Prompt, Flight number is not in Flight Table")

def delete():
    flight_number=entry1.get()
    if flight_number:

        con=sqlite3.connect("Airline.db")
        cur=con.cursor()
        cur.execute('''delete from flights where flight_number=?

                    ''',(flight_number,))
        con.commit()
        con.close()
        if cur.rowcount >0:
            msg.showinfo("PROMPT, RECORD DEFETED SUCCESSFULLY")

        else:
            msg.showinfo("PROMPT, FLIGHT NUMBER IS NOT IN FLIGHT TABLE")
    else:
        msg.showinfo("PROMPT, ENTER A FLIGHT NUMBER TO DELETE THE FLLIGHT")

#search and delete user

def Find_User():
    user_id= Entry_ID.get()
    if user_id:
        con= sqlite3.connect("Airline.db")
        cur = con.cursor()
        cur.execute('''SELECT id, userName, userRole FROM users WHERE id = ?''', (user_id,))
        
        results=cur.fetchone()
        con.close()
        if results:
            Entry_FullName.insert(0, results[1])
            User_Role.insert(0, results[2])

        else:
            msg.showinfo("Prompt, message does not exist in flight table")    
            Entry_ID.delete(0, tk.END)
            Entry_FullName.delete(0, tk.END)
            User_Role.delete(0, tk.END)        



label1=tk.Label(master, text="FLIGHT DASHBOARD", font=("verdana",40,"bold underline"), foreground="#ffffff",background="#141444")
label1.place(x=200,y=0)



leftframe=tk.Frame(master,width=500,height=1000)
leftframe.place(x=0,y=150)

label2=tk.Label(leftframe, text="flight_number", foreground="#000000", font=("verdana,",12,"bold"))
label2.place(x=0,y=30)

entry1=tk.Entry(leftframe, width=30, border=5)
entry1.place(x=160, y=30)

label3=tk.Label(leftframe, text="origin", foreground="#000000", font=("verdana,",12,"bold"))
label3.place(x=0,y=60)

entry2=tk.Entry(leftframe, width=30, border=5)
entry2.place(x=160, y=60)

label4=tk.Label(leftframe, text="depature_time", foreground="#000000", font=("verdana,",12,"bold"))
label4.place(x=0,y=90)

entry3=tk.Entry(leftframe, width=30, border=5)
entry3.place(x=160, y=90)

label5=tk.Label(leftframe, text="Arrival_Time", foreground="#000000", font=("verdana,",12,"bold"))
label5.place(x=0,y=120)

entry4=tk.Entry(leftframe, width=30, border=5)
entry4.place(x=160, y=120)

label6=tk.Label(leftframe, text="Destination", foreground="#000000", font=("verdana,",12,"bold"))
label6.place(x=0,y=150)

entry5=tk.Entry(leftframe, width=30, border=5)
entry5.place(x=160, y=150)

button_add=tk.Button(leftframe, text="Add Flight", fg="#ffffff", bg="#000000", command=Add) 
button_add.place(x=160, y=180)

button_search=tk.Button(leftframe, text="Search", fg="#ffffff", bg="#000000", command=search)
button_search.place(x=230, y=180)

button_update=tk.Button(leftframe, text="Update", fg="#ffffff", bg="#000000", command=update)
button_update.place(x=280, y=180)

button_delete=tk.Button(leftframe, text="Delete", fg="#ffffff", bg="#000000", command=delete)
button_delete.place(x=335, y=180)

# button to front desk

Label_front = tk.Button(master, text = "Go to Front desk", font = ("Verdana", 20, "bold"), bg = "white", fg = "#3B3B3F", command = Front_Desk)
Label_front.place(x=600, y=100) 

# user deleting area

Label_ID = tk.Label(master, text = "ID", font  = ("Verdana", 10, "bold"), bg = "#141444", fg = "white")
Label_ID.place(x=0, y=450)

Entry_ID = tk.Entry(master, width=50)
Entry_ID.place(x=100, y=450)

Label_FullName = tk.Label(master, text = "Username", font = ("Verdana", 10, "bold"), bg = "#141444", fg = "White")
Label_FullName.place(x=0, y=500)

Entry_FullName = tk.Entry(master, width = 50)
Entry_FullName.place(x=100, y=500)

Label_UserRole = tk.Label(master, text = "UserRole", font = ("Verdana", 10, "bold"), bg = "#141444", fg = "White")
Label_UserRole.place(x=0, y=550)

User_Role = ["Admin", "User"]
User_Role = ttk.Combobox(master, width=47, value = User_Role)
User_Role.place(x=100, y=550)

button_find=tk.Button(master, text="Find User", bg= "white", fg="#000000", command=Find_User)
button_find.place(x=100, y=600)

buttondelete= tk.Button(master, text="Delete User", bg="white", fg="#f00")
buttondelete.place(x=200, y=600)

rightframe=tk.Frame(master, width=500, height=1000, background="#80184c")
rightframe.place(x=500,y=150)

label_right_flight_booking=tk.Label(rightframe, text="Flightbooking")
label_right_flight_booking.place(x=0, y=0)

cols=["ID", "Flight Number", "Origin","Depature Time", "Arrival Time", "Destination"]

tree=ttk.Treeview(rightframe, columns=cols, show="headings")

for col in cols:
    tree.heading(col, text= col)
    tree.column(col, width= 85)
tree.place(x=0, y=50)



label_rightframe_passenger_manifest=tk.Label(rightframe, text="Passenger Manifest")
label_rightframe_passenger_manifest.place(x=0, y=300)
colsp=["ID", "Name", "Age", "Passport Number", "Contact"]

tree_passenger=ttk.Treeview(rightframe, columns=colsp, show="headings")

for colp in colsp:
    tree_passenger.heading(colp, text=colp)
    tree_passenger.column(colp, width=85)
tree_passenger.place(x=0, y=350)

display_data()

display_passengers()


master.mainloop()