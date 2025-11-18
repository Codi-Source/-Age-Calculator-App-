from tkinter import *
from datetime import datetime

window = Tk()
window.title("Age Calculator App")
window.geometry("400x400")

frame = Frame(master=window,height=200,width = 360,bg="lightgreen")
label1 = Label(frame,text="Birth Month",bg="black",fg= "white",width = 12)
label2 = Label(frame,text="Birth Month Day",bg="black",fg= "white",width = 12)
label3 = Label(frame,text="Year of Birth",bg="black",fg= "white",width = 12)

birthmonth= Entry(frame)
day = Entry(frame)
year = Entry(frame)
textbox = Text(bg = "white",fg = "black")

def display():
    birth_month = int(birthmonth.get())
    birth_day = int(day.get())
    birth_year = int(year.get())
    dob = datetime(birth_year,birth_month,birth_day)
    today = datetime.today()
    age = today.year-dob.year
    if(today.month,today.day)<(dob.month,dob.day):
        age -= 1
    textbox.insert(END,"Your age is ")
    textbox.insert(END,age)
    textbox.insert(END,"Years")
button = Button(text="Find Age",command=display,bg = "grey")
frame.place(x=20,y=0)
label1.place(x=20,y=20)
label2.place(x=20,y=80)
label3.place(x=20,y=140)
birthmonth.place(x=150,y=20)
day.place(x=150,y=80)
year.place(x=150,y=140)
textbox.place(x=130,y=210)
button.place(y=250)


window.mainloop()