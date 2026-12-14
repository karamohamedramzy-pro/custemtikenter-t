
from customtkinter import *

root = CTk()

root.geometry("600x400+400+100")
root.title("Custom Tkinter Example learning test")

root.minsize(width=400, height=400)
root.resizable(width=False, height=False)

root._set_appearance_mode("system")

# ===== Radio Button =====

radio_var = IntVar(value=0)

def radio_event():
    print(f"Radio button value: {radio_var.get()}")

radio = CTkRadioButton(
    root,
    text="Radio Button",
    width=50,
    height=50,
    radiobutton_width=30,
    radiobutton_height=30,
    fg_color="red",
    border_color="blue",
    variable=radio_var,
    value=1,
    command=radio_event
)

radio1 = CTkRadioButton(
    root,
    text="Python",
    variable=radio_var,
    value=11,
    command=radio_event
)

radio2 = CTkRadioButton(
    root,
    text="PHP",
    variable=radio_var,
    value=2,
    command=radio_event
)

radio3 = CTkRadioButton(
    root,
    text="Java",
    variable=radio_var,
    value=3,
    command=radio_event
)


radio.place(x=100, y=50)
radio1.place(x=100, y=100)
radio2.place(x=100, y=150)
radio3.place(x=100, y=200)

root.iconbitmap("logo.ico")

root.mainloop()



