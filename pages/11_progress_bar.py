from layout import *


def create_ui(parent):


    #===== progress bar =====

    pro = CTkProgressBar(
        parent,
        width=200,
        height=20,
        corner_radius=30,
        progress_color="green",
        fg_color="red",
        border_width=2,
        border_color="blue"
    
    )

    pro.place(x=100, y=250)

    pro.start()  # Start the progress bar animation










