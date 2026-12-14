'''
from customtkinter import * 
from PIL import Image #pip install pillow



root = CTk()

#hajm nafida
#centering the window
root.geometry("600x400+400+100")
root.title("Custom Tkinter Example learning test")


#root.maxsize(width=700, height=500)

root.minsize(width=400, height=400)
root.resizable(width=False, height=False)

#backgrawnd
root.configure(fg_color='blue')

# the bar color
#root._set_appearance_mode("dark")
#root._set_appearance_mode("light")
root._set_appearance_mode("system")



# icon the app
root.iconbitmap("logo.ico")


'''

from layout import *
from PIL import Image

def create_ui(parent):

    
    # Track label visibility
    label_visible = False



    #=======butoon=========

    def test():

        nonlocal label_visible

        if label_visible:
            lbl.place_forget()
            label_visible = False

        else:
            lbl.place(x=200, y=350)
            label_visible = True


    # -------- LABEL --------

    lbl = CTkLabel(
        master=parent,
        text="Hello World",
        font=("Arial", 25, "bold")
    )



    img = CTkImage(Image.open("tb-icon-and-logo-vector.jpg"), size=(50, 50))



    btn= CTkButton(parent, text="print",width=100,height=45,
                   font=('Arial', 20, 'bold'),
                   corner_radius=20,fg_color='green',hover_color='red',
                   border_width=5,border_color='yellow',text_color='black',
                   image=img ,
                   compound='top'
                   ,command=test
                   )
    btn.place(x=200, y=250)







#root.mainloop()