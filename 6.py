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

#---------------textbox----------------

textbox = CTkTextbox(root, width=300, height=200,
                      border_width=5, corner_radius=20,
                        border_color='green', fg_color='pink', text_color='red', 
                        border_spacing=10,
                        scrollbar_button_color='blue', scrollbar_button_hover_color='red',

                        font=('Arial', 15, 'bold'))

textbox.place(x=150, y=100)

textbox.insert("0.0", "hello world kr"+"\n"+"always learn and practice"+"\n"+" never give up \n"*10)



# icon the app
root.iconbitmap("logo.ico")


root.mainloop()