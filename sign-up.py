from tkinter import *
from PIL import Image, ImageTk
import databaseconnect
import sqlite3
import subprocess
from tkinter import ttk


userRole=[
    "Admin",
    "user"
]
top=Tk()
top.geometry("700x500+300+0")
top.title("Main page Grid")
top.configure(background="#40ffdc")
top.resizable(0,0)

from tkinter import messagebox as msg
image=Image.open("./bg.jpg")
# image = image.resize((150,150))
photo=ImageTk.PhotoImage(image)

def sign_up():
    subprocess.Popen(["python","place.py"])

def sign():
    fullname=entry1.get()
    username=entry2.get()
    userrole=entry5user.get()
    password=entry3.get()
    remark=text1.get("1.0","end")

    if fullname =="" or password =="" or username=="" or remark=="":
        msg.showinfo("Alert","Empty record not allowed, please fill all the fields")
    else:
        con=sqlite3.connect("Airline.db")
        cur=con.cursor()
    try:
        cur.execute('''INSERT INTO users(
                    fullname,username,userrole,password,remark
                    )
                    VALUES(?,?,?,?,?)''',(fullname,username,userrole,password,remark))
        con.commit()
        msg.showinfo("ALERT, SUCCESSFULLY REGISTERED")
        top.destroy()
        sign_up()

    except:
        msg.showinfo("ALERT!","record already exists")
        top.destroy()

image_label=Label(top,image=photo)
# image_label.grid(row=0,column=0)
image_label.place(relwidth=1, relheight=1)
#Label widget
label1=Label(top,text="SignUp Page", font=("verdana",20,"bold"), foreground="black",background="#40ffdc")
label1.grid(row=0, column=1)

label2=Label(top, text="Full Name", font=("verdana", 10,"bold"),foreground="black",background="#40ffdc")
label2.grid(row=1, column=0)


entry1=Entry(top,width=50,relief=FLAT)
entry1.grid(row=1, column=1)

label3=Label(top,text="username", font=("verdana",10,"bold"),foreground="black",background="#40ffdc")
label3.grid(row=2,column=0)

entry2=Entry(top,width=50,relief=FLAT)
entry2.grid(row=2,column=1,pady=10)

label4=Label(top, text="password", font=("verdana",10, "bold"),foreground="black",background="#40ffdc")
label4.grid(row=3,column=0)

entry3=Entry(top,width=50,relief=FLAT,show="*")
entry3.grid(row=3,column=1,pady=10)

label6user=Label(top, text="User Role", font=("verdana", 10, "bold"),foreground="black",background="#40ffdc")
label6user.grid(row=4,column=0)

entry5user=ttk.Combobox(top,width=50,value=userRole)
entry5user.grid(row=4,column=1)

label5=Label(top, text="Remark", font=("verdana", 10, "bold"),foreground="black",background="#40ffdc")
label5.grid(row=5,column=0)

text1=Text(top,width=30,height=10,relief=FLAT)
text1.grid(row=5 ,column=1,pady=20)

btn=Button(top, text="Sign up",width=10, command=sign)
btn.grid(row=6,column=1)


top.mainloop()
