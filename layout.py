
from customtkinter import *


def setup_layout(root):
    root.geometry("1000x700")
    root.title("CustomTkinter Learning")
    root.minsize(800, 600)
    root.resizable(True, True)

    root.configure(fg_color="#1e293b")
    set_appearance_mode("system")

    try:
        root.iconbitmap("logo.ico")
    except Exception:
        pass


def setup_container(parent):
    parent.configure(fg_color="transparent")
