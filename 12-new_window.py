
from customtkinter import *

root = CTk()

root.geometry("600x400+400+100")
root.title("Custom Tkinter Example learning test")

root.minsize(width=400, height=400)
root.resizable(width=False, height=False)

root._set_appearance_mode("system")




#===== new window =====

def button_click():
    new_window = CTkToplevel()
    new_window.geometry("400x300+500+200")

    b1 = CTkButton(
        new_window,text="Close",
        width=100,
        height=50,
        corner_radius=10,
        border_width=2,
        border_color="blue",
        fg_color="green",
        hover_color="red",
        command=new_window.destroy
    )
    b1.pack(pady=20)



btn =CTkButton(
    root,
    text="Click Me",
    width=100,
    height=50,
    corner_radius=10,
    border_width=2,
    border_color="blue",
    fg_color="green",
    hover_color="red",
    command=button_click
)





btn.pack(pady=20)





root.mainloop()