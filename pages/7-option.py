
from layout import *


def create_ui(parent):
    



  #=======option menu=========

  op= CTkOptionMenu(parent, values=["Option 1", "Option 2", "Option 3"],
                     width=250, height=50, corner_radius=30,
                       fg_color='gray',font=('Arial', 20, 'bold'),text_color='white',
                       dropdown_fg_color='gray',dropdown_text_color='white',dropdown_hover_color='blue',dropdown_font=('Arial', 15, 'bold'),
                        button_color='red', button_hover_color='green',

                       )

  op.place(x=100, y=100)
  op.set("select an option")





