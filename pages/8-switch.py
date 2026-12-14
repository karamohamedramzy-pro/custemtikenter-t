

from layout import *


def create_ui(parent):
    #==========switch ===========

    switch_var = StringVar(value="on")

    def event():
        if switch_var.get() == "active":
            set_appearance_mode("dark")
        elif switch_var.get() == "inactive":
            set_appearance_mode("light")

        else:
            set_appearance_mode("system")
    

    switch = CTkSwitch(
        parent,
        fg_color='green',
        variable=switch_var,
        onvalue="active",
        offvalue="inactive",
        command=event,
        text="Switch Mode"

    )

    switch.place(x=100, y=100)


