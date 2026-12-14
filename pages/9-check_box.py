
from layout import *

def create_ui(parent):




    #=====check box ========

    checbox_var = StringVar(value="off")

    def chek_value():
        var = checbox_var.get()
        print(f"Check box value: {var}")

    checbox = CTkCheckBox(
        parent,
        text="Check Box",
            fg_color='green',
        checkbox_width=20,
        checkbox_height=20,
        border_width=2,
        border_color='red',
        corner_radius=10,
        hover_color='blue',
        variable=checbox_var,
        onvalue="on",
        offvalue="off",
        command=chek_value

    )

    checbox.place(x=100, y=50)





