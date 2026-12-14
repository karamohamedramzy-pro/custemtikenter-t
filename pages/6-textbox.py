from layout import *

def create_ui(parent):


  #---------------textbox----------------

  textbox = CTkTextbox(parent, width=300, height=200,
                        border_width=5, corner_radius=20,
                          border_color='green', fg_color='pink', text_color='red', 
                          border_spacing=10,
                          scrollbar_button_color='blue', scrollbar_button_hover_color='red',

                          font=('Arial', 15, 'bold'))

  textbox.place(x=150, y=100)

  textbox.insert("0.0", "hello world kr"+"\n"+"always learn and practice"+"\n"+" never give up \n"*10)





