from customtkinter import *

def create_ui(parent):

    lbl = CTkLabel(
        master=parent,
        text="Hello World",
        font=("Arial", 25, "bold")
    )

    lbl.pack(pady=50)