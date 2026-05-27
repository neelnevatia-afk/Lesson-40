from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("Virus Scan")
window.geometry("400x300")
a=Button(window,text="Scan Virus")
def scan_virus(event):
    messagebox.showinfo("Virus Scan","Virus Scanning Completed!")

a.bind("<Button-1>", scan_virus)
a.pack()

window.mainloop()