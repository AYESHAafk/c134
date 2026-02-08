from tkinter import *
window = Tk()
window.title("Product")
window.geometry("600x300")
window.configure(bg="#5B1919")

frame=Frame(master=window,height=200,width=360,bg="#EC7D7D")

lbl1=Label(frame,text="Full Name",bg="#EBA5A5",fg="black",width=12)
lbl2=Label(frame,text="Email ID",bg="#EBA5A5",fg="black",width=12)
lbl3=Label(frame,text="Enter Password",bg="#EBA5A5",fg="black",width=12)

nameentry=Entry(frame)
emailentry=Entry(frame)
passentry=Entry(frame,show="*")

def display():
    name=nameentry.get()
    greet="hey "+name
    message="\nCongratulations on your new account!"
    textbox.insert(END,greet)
    textbox.insert(END,message)

textbox=Text(bg="#EFC3C3",fg="black")
btn=Button(text="Create Account",command=display,bg="#EBA5A5")    
# Arrange all widgets

frame.place(x=20, y=0)

lbl1.place(x=20, y=20)

nameentry.place(x=150, y=20)

lbl2.place(x=20, y=80)

emailentry.place(x=150, y=80)

lbl3.place(x=20, y=140)

passentry.place(x=150, y=140)

btn.place(x=130, y=210)

textbox.place(y=250)

window.mainloop()
    


