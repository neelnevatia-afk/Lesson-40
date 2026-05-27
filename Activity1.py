from tkinter import *
window = Tk()
window.title("Event Handler")
window.geometry("400x300")
a=Button(window,text="Click Me")
a.pack()
a.bind("<Button-1>",lambda event:print("Button Clicked"))

window.mainloop()
