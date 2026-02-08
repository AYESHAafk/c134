from tkinter import *
window = Tk()
window.title("Product")
window.geometry("600x300")
window.configure(bg="#EBA5A5")
nums =[[9,8,7],[6,5,4],[3,2,1],['#',0,'*']]

for i in range(4):
    window.columnconfigure(i,weight=1,minsize=75)
    window.rowconfigure(i,weight=1,minsize=50)

for i in range(4):
    for j in range(3):
        frame=Frame(master=window,relief=SUNKEN,borderwidth=1,bg="#EBA5A5")
        frame.grid(row=i,column=j,sticky="nsew")
        lbl=Label(master=frame,text=nums[i][j],bg="#EBA5A5",font=('Arial',18))
        lbl.pack(padx=5,pady=5)

window.mainloop()

