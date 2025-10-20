import tkinter as tk
from PIL import Image, ImageTk
import databaseconnect
import sqlite3
import subprocess
from tkinter import messagebox as msg
from tkinter import ttk

userRole=[
    "Admin",
    "user"
]

master=tk.Tk()
master.geometry("490x300+300+0")
master.title("Main Page")
master.configure(background="#40ffdc")
image=Image.open("./bg.jpg")
photo=ImageTk.PhotoImage(image)
image_label=tk.Label(master,image=photo)
image_label.place(relwidth=1, relheight=1)

def frontOffice():
    subprocess.Popen(["python","office.py"])

def main():
    subprocess.Popen(["python", "admin.py"])


def login():
    username=entry1.get()
    userrole=entry4.get()
    password=entry2.get()
    if username =="" or password =="":
        msg.showinfo("Alert", "Please enter both username and password")
    con=sqlite3.connect("Airline.db")
    cur=con.cursor()
    cur.execute('''select * from users where username=? and password=?
    ''',(username,password))
    result=cur.fetchone()
    if result:
        msg.showinfo("Alert","login successful")
        master.destroy()
        if userrole.lower() =="admin":
            main()
        elif userrole.lower() == "user":
            frontOffice()
    else:
        msg.showwarning("Warning, UNAUTHORIZED ACCESS.")



#label widget
label1=tk.Label(master,text="Signup Page",font=("verdana",20,"bold"),foreground="black",background="#40ffdc",underline=5)
label1.place(x=180,y=0)

label2=tk.Label(master, text="Username",font=("verdana",10,),foreground="black",background="#40ffdc")
label2.place(x=0,y=40)

entry1=tk.Entry(master,width=50)
entry1.place(x=150,y=48)

label4user=tk.Label(master, text="User Role",font=("verdana",10,),foreground="black",background="#40ffdc")
label4user.place(x=0,y=80)

entry4=tk.ttk.Combobox(master,width=50,values=userRole)
entry4.place(x=150,y=80)

label3=tk.Label(master, text="password",font=("verdana",10,),foreground="black",background="#40ffdc")
label3.place(x=0,y=120)

entry3=tk.Entry(master,width=50,show="*")
entry3.place(x=150,y=120)

entry2=tk.Entry(master,width=50)
entry2.place(x=150,y=120)

btn=tk.Button(master, text="Sign in",width=10, command=login )
btn.place(x=220,y=160)

master.mainloop()