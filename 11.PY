
from customtkinter import *

root = CTk()

root.geometry("600x400+400+100")
root.title("Custom Tkinter Example learning test")

root.minsize(width=400, height=400)
root.resizable(width=False, height=False)

root._set_appearance_mode("system")







#===== progress bar =====

pro = CTkProgressBar(
    root,
    width=200,
    height=20,
    corner_radius=30,
    progress_color="green",
    fg_color="red",
    border_width=2,
    border_color="blue",

)

pro.place(x=100, y=250)

pro.start()  # Start the progress bar animation











root.mainloop()