from tkinter import *
from PIL import Image, ImageTk
import tkinter.messagebox as msg
import sqlite3

master = Tk()
master.title("User Dashboard")
master.geometry("500x500+300+0")
master.configure(background="#FF40b6")
master.resizable(0,0)

def save_passenger():
    name=entryOne.get()
    age=entryTwo.get()
    gender=entryThree.get()
    passport_no=entryFour.get()
    contact_no=entryFive.get()
    # flight_id=entrySix.get()
    # passenger_id=entrySeven.get()

    if name== "" or age== "" or gender== "" or passport_no== "" or contact_no== "":
        msg.showinfo("Alert, all fields are required")
        return
    con=sqlite3.connect("Airline.db")
    cur=con.cursor()
    cur.execute(
    '''SELECT COUNT(*) FROM passengers WHERE passport_no = ?''',
    (passport_no,)
)

    
    exist=cur.fetchone()[0]
    if exist:
        msg.showerror("'ERROR, PASSENGER WITH THIS PASSPORT NUMBER ALREADY EXIST ")
    else:
        cur.execute('''INSERT INTO passengers (name,age,gender,passport_no,contact_no)
                    values(?,?,?,?,?)
                    ''',(name,age,gender,passport_no,contact_no))
    con.commit()
    msg.showinfo("SUCCESS, PASSENGER DETAILS SAVED SUCCESSFULLY")

    entryOne.delete(0, END)
    entryTwo.delete(0, END)
    entryThree.delete(0, END)
    entryFour.delete(0, END)
    entryFive.delete(0, END)
    entrySix.delete(0, END)
    entrySeven.delete(0, END)
    

labelOne = Label(master, text="Front Office Account", font=("verdana", 30, "bold"), bg="#ff40b6")
labelOne.place(x=10, y=0)

labelTwo = Label(master, text="Name:", font=("verdana", 12), bg="#ff40b6")
labelTwo.place(x=50, y=80)

entryOne = Entry(master, width=47, relief=FLAT)
entryOne.place(x=167, y=80)

labelThree = Label(master, text="Age:", font=("verdana", 12), bg="#ff40b6")
labelThree.place(x=50, y=110)

entryTwo = Entry(master, width=47, relief=FLAT)
entryTwo.place(x=167, y=110)

labelFour = Label(master, text="Gender:", font=("verdana", 12), bg="#ff40b6")
labelFour.place(x=50, y=140)

entryThree = Entry(master, width=47, relief=FLAT)
entryThree.place(x=167, y=140)

labelFive = Label(master, text="passport_no.:", font=("verdana", 12), bg="#ff40b6")
labelFive.place(x=50, y=170)

entryFour = Entry(master, width=47, relief=FLAT)
entryFour.place(x=167, y=170)

LabelSix = Label(master, text="Contact_no.:", font=("verdana", 12), bg="#ff40b6")
LabelSix.place(x=50, y=200)

entryFive = Entry(master, width=47, relief=FLAT)
entryFive.place(x=167, y=200)

labelSeven = Label(master, text="Flight_Id:", font=("verdana", 12), bg="#ff40b6")
labelSeven.place(x=50, y=230)

entrySix = Entry(master, width=47, relief=FLAT)
entrySix.place(x=167, y=230)

labelEight = Label(master, text="Passenger_Id:", font=("verdana", 12), bg="#ff40b6")
labelEight.place(x=50, y=260)

entrySeven = Entry(master, width=47, relief=FLAT)
entrySeven.place(x=167, y=260)

btnSaveFlight = Button(master, text="Save Flight", bg="#ffffb6", fg="#000000", command=save_passenger)
btnSaveFlight.place(x=200, y=290)

btnBookFlight = Button(master, text="Book Flight", bg="#ffffb6", fg="#000")
btnBookFlight.place(x=350, y=290)



master.mainloop()