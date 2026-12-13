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
#root.configure(fg_color='#1e1e1e')

# the bar color
#root._set_appearance_mode("dark")
#root._set_appearance_mode("light")
root._set_appearance_mode("system")



# icon the app
root.iconbitmap("logo.ico")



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
    root,
    fg_color='green',
    variable=switch_var,
    onvalue="active",
    offvalue="inactive",
    command=event,
    text="Switch Mode"

)

switch.place(x=100, y=100)


root.mainloop()