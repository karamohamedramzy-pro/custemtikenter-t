# 33
'''
from customtkinter import * 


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


def create_ui(parent):






  #======== enter the app ==========
  
  en = CTkEntry(parent, placeholder_text="Enter your name",placeholder_text_color='red', width=200, height=30, border_width=6,border_color='green', corner_radius=10)
  en.place(x=200, y=150)
  
  
  en1 = CTkEntry(parent, placeholder_text="Enter your email",placeholder_text_color='red',
                  width=200, height=30, border_width=6,border_color='green',
                    corner_radius=10,font=('Arial', 15, 'bold'),fg_color='transparent',text_color='red')
  en1.place(x=200, y=200)






#root.mainloop()