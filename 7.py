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






#=======option menu=========

op= CTkOptionMenu(root, values=["Option 1", "Option 2", "Option 3"],
                   width=250, height=50, corner_radius=30,
                     fg_color='gray',font=('Arial', 20, 'bold'),text_color='white',
                     dropdown_fg_color='gray',dropdown_text_color='white',dropdown_hover_color='blue',dropdown_font=('Arial', 15, 'bold'),
                      button_color='red', button_hover_color='green',

                     )

op.place(x=100, y=100)
op.set("select an option")





root.mainloop()