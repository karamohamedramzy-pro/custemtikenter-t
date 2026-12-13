
import os
import importlib.util
from customtkinter import *

# ================= WINDOW =================

root = CTk()
root.geometry("900x650")
root.title("CustomTkinter Learning")
root.minsize(600, 500)
root._set_appearance_mode("system")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

icon_path = os.path.join(BASE_DIR, "logo.ico")
if os.path.exists(icon_path):
    root.iconbitmap(icon_path)


# ================= LESSON FILES =================

files = {
    1: "1.py",
    2: "2-frame.py",
    3: "3-labl.py",
    4: "4-entre.py",
    5: "5.py",
    6: "6.py",
    7: "7.py",
    8: "8.py",
    9: "9.py",
    10: "10.py",
    11: "11.PY",
    12: "12.py"
}


# ================= HOME PAGE =================

home_frame = CTkFrame(root, fg_color="transparent")
home_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

CTkLabel(
    home_frame,
    text="CustomTkinter Lessons",
    font=("Arial", 28, "bold")
).pack(pady=(35, 5))

CTkLabel(
    home_frame,
    text="Select a lesson to start learning",
    font=("Arial", 14)
).pack(pady=5)

grid_frame = CTkFrame(home_frame, fg_color="transparent")
grid_frame.pack(fill="both", expand=True, padx=50, pady=25)

for col in range(4):
    grid_frame.grid_columnconfigure(col, weight=1)

for row in range(3):
    grid_frame.grid_rowconfigure(row, weight=1)


# ================= VIEWER PAGE =================

viewer_frame = CTkFrame(root, fg_color="transparent")

# Top frame: 10%

top_frame = CTkFrame(
    viewer_frame,
    fg_color="#2563EB",
    corner_radius=0
)

top_frame.place(
    relx=0,
    rely=0,
    relwidth=1,
    relheight=0.10
)

# Content frame: 90%

content_frame = CTkFrame(
    viewer_frame,
    fg_color="transparent",
    corner_radius=0
)

content_frame.place(
    relx=0,
    rely=0.10,
    relwidth=1,
    relheight=0.90
)


# ================= TOP BAR =================

def go_home():

    viewer_frame.place_forget()
    home_frame.place(
        relx=0,
        rely=0,
        relwidth=1,
        relheight=1
    )


back_button = CTkButton(
    top_frame,
    text="← Home",
    width=100,
    fg_color="white",
    text_color="#2563EB",
    hover_color="#DBEAFE",
    command=go_home
)

back_button.place(relx=0.02, rely=0.5, anchor="w")


lesson_title = CTkLabel(
    top_frame,
    text="Lesson",
    font=("Arial", 17, "bold"),
    text_color="white"
)

lesson_title.place(relx=0.40, rely=0.5, anchor="center")


# ================= SWITCH =================

view_var = BooleanVar(value=True)

switch = CTkSwitch(
    top_frame,
    text="Show Code",
    variable=view_var,
    onvalue=True,
    offvalue=False,
    command=lambda: toggle_view()
)

switch.place(relx=0.98, rely=0.5, anchor="e")


# ================= CURRENT LESSON =================

current_lesson = None


def clear_content():

    for widget in content_frame.winfo_children():
        widget.destroy()


# ================= SHOW CODE =================

def show_code():

    clear_content()

    filename = files[current_lesson]
    file_path = os.path.join(BASE_DIR, filename)

    if os.path.exists(file_path):

        with open(file_path, "r", encoding="utf-8", errors="replace") as file:
            code = file.read()

    else:
        code = f"# File not found: {filename}"

    code_text = CTkTextbox(
        content_frame,
        font=("Consolas", 14),
        wrap="none"
    )

    code_text.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    code_text.insert("1.0", code)
    code_text.configure(state="disabled")


# ================= RUN LESSON =================

def run_lesson():

    clear_content()

    filename = files[current_lesson]
    file_path = os.path.join(BASE_DIR, filename)

    try:

        if not os.path.exists(file_path):
            raise FileNotFoundError(filename)

        module_name = f"lesson_{current_lesson}"

        spec = importlib.util.spec_from_file_location(
            module_name,
            file_path
        )

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # Build lesson inside content_frame

        if not hasattr(module, "create_ui"):
            raise AttributeError(
                f"{filename} must contain create_ui(parent)"
            )

        module.create_ui(content_frame)

    except Exception as error:

        error_label = CTkLabel(
            content_frame,
            text=f"Unable to run lesson:\n\n{error}",
            font=("Arial", 16),
            text_color="#EF4444",
            wraplength=650
        )

        error_label.pack(expand=True)


# ================= SWITCH EVENT =================

def toggle_view():

    if view_var.get():
        show_code()
    else:
        run_lesson()


# ================= OPEN LESSON =================

def open_lesson(number):

    global current_lesson

    current_lesson = number

    home_frame.place_forget()

    viewer_frame.place(
        relx=0,
        rely=0,
        relwidth=1,
        relheight=1
    )

    lesson_title.configure(
        text=f"Lesson {number} - {files[number]}"
    )

    # Default: Show code

    view_var.set(True)
    show_code()


# ================= LESSON BUTTONS =================

for number in range(1, 13):

    button = CTkButton(
        grid_frame,
        text=str(number),
        font=("Arial", 26, "bold"),
        corner_radius=15,
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        command=lambda n=number: open_lesson(n)
    )

    row = (number - 1) // 4
    col = (number - 1) % 4

    button.grid(
        row=row,
        column=col,
        padx=12,
        pady=12,
        sticky="nsew"
    )


# ================= START =================

root.mainloop()
