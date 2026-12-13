
from customtkinter import *


def setup_layout(root):
    # Window settings
    root.geometry("800x600")
    root.title("Custom Tkinter Example learning test")

    root.minsize(width=800, height=600)
    root.resizable(width=False, height=False)

    # Background
    root.configure(fg_color="blue")

    # Appearance mode
    root._set_appearance_mode("system")

    # Window icon
    root.iconbitmap("logo.ico")
