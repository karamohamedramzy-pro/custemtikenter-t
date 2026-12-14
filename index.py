
import os
import sys
import importlib.util
import traceback

from pathlib import Path
from customtkinter import *

from layout import setup_layout, setup_container


# ==========================================
# PROJECT SETTINGS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
PAGES_DIR = BASE_DIR / "pages"

LESSONS = {
    1: "1-start.py",
    2: "2-frame.py",
    3: "3-labl.py",
    4: "4-entre.py",
    5: "5-butoon.py",
    6: "6-textbox.py",
    7: "7-option.py",
    8: "8-switch.py",
    9: "9-check_box.py",
    10: "10-Radio_Button.py",
    11: "11_progress_bar.py",
    12: "12-new_window.py",
}


# ==========================================
# MAIN WINDOW
# ==========================================

root = CTk()
setup_layout(root)


# ==========================================
# APPLICATION STATE
# ==========================================

current_lesson = None
current_module = None


# ==========================================
# HOME PAGE
# ==========================================

home_frame = CTkFrame(
    root,
    fg_color="transparent"
)

home_frame.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=30
)

home_title = CTkLabel(
    home_frame,
    text="CustomTkinter Learning",
    font=("Arial", 30, "bold")
)

home_title.pack(pady=(20, 5))

home_subtitle = CTkLabel(
    home_frame,
    text="Choose a lesson to start learning",
    font=("Arial", 15),
    text_color="gray"
)

home_subtitle.pack(pady=(0, 30))


# Lessons grid

lessons_grid = CTkFrame(
    home_frame,
    fg_color="transparent"
)

lessons_grid.pack(
    fill="both",
    expand=True
)

for column in range(4):
    lessons_grid.grid_columnconfigure(column, weight=1)

for row in range(3):
    lessons_grid.grid_rowconfigure(row, weight=1)


# ==========================================
# LESSON VIEWER
# ==========================================

viewer_frame = CTkFrame(
    root,
    fg_color="transparent"
)

# Top bar: 10%
top_frame = CTkFrame(
    viewer_frame,
    height=70,
    corner_radius=10
)

top_frame.place(
    relx=0,
    rely=0,
    relwidth=1,
    relheight=0.10
)

top_frame.pack_propagate(False)


# Content area: 90%
content_frame = CTkFrame(
    viewer_frame,
    corner_radius=10
)

content_frame.place(
    relx=0,
    rely=0.11,
    relwidth=1,
    relheight=0.89
)

setup_container(content_frame)


# ==========================================
# TOP BAR WIDGETS
# ==========================================

back_button = CTkButton(
    top_frame,
    text="← Home",
    width=100,
    command=lambda: go_home()
)

back_button.pack(
    side="left",
    padx=15,
    pady=10
)


lesson_title = CTkLabel(
    top_frame,
    text="Lesson",
    font=("Arial", 18, "bold")
)

lesson_title.pack(
    side="left",
    padx=15,
    expand=True
)


view_var = BooleanVar(value=True)

view_switch = CTkSwitch(
    top_frame,
    text="Show Code",
    variable=view_var,
    onvalue=True,
    offvalue=False,
    command=lambda: toggle_view()
)

view_switch.pack(
    side="right",
    padx=20,
    pady=10
)


# ==========================================
# CONTENT FUNCTIONS
# ==========================================

def clear_content():
    global current_module

    for widget in content_frame.winfo_children():
        widget.destroy()

    current_module = None


def show_message(message, color="white"):
    label = CTkLabel(
        content_frame,
        text=message,
        font=("Arial", 16),
        text_color=color,
        wraplength=700
    )

    label.pack(
        padx=30,
        pady=30
    )





# ==========================================
# SHOW SOURCE CODE
# ==========================================

def show_code():
    clear_content()

    filename = LESSONS[current_lesson]
    file_path = PAGES_DIR / filename

    if not file_path.exists():
        show_message(
            f"File not found:\n{file_path}",
            color="red"
        )
        return

    try:
        source_code = file_path.read_text(encoding="utf-8")

        # ===== TOOLBAR =====

        toolbar = CTkFrame(
            content_frame,
            fg_color="transparent"
        )

        toolbar.pack(
            fill="x",
            padx=15,
            pady=(10, 0)
        )

        # ===== COPY FUNCTION =====

        def copy_code():
            root.clipboard_clear()
            root.clipboard_append(source_code)
            root.update()

            copy_button.configure(text="Copied!")

        # ===== COPY BUTTON =====

        copy_button = CTkButton(
            toolbar,
            text="Copy Code",
            width=110,
            height=32,
            fg_color="#168044",
            hover_color="#126435",
            command=copy_code
        )

        copy_button.pack(side="right")

        # ===== CODE VIEWER =====

        code_box = CTkTextbox(
            content_frame,
            font=("Consolas", 14),
            wrap="none"
        )

        code_box.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        code_box.insert("1.0", source_code)
        code_box.configure(state="disabled")

    except Exception as error:
        show_message(
            f"Error reading file:\n{error}",
            color="red"
        )


# ==========================================
# RUN LESSON INSIDE CONTENT FRAME
# ==========================================

def run_lesson():
    global current_module

    clear_content()

    filename = LESSONS[current_lesson]
    file_path = PAGES_DIR / filename

    if not file_path.exists():
        show_message(
            f"File not found:\n{file_path}",
            color="red"
        )
        return

    try:
        module_name = f"lesson_{current_lesson}"

        spec = importlib.util.spec_from_file_location(
            module_name,
            file_path
        )

        if spec is None or spec.loader is None:
            raise ImportError("Could not load lesson module.")

        module = importlib.util.module_from_spec(spec)

        sys.modules[module_name] = module
        spec.loader.exec_module(module)

        current_module = module

        if not hasattr(module, "create_ui"):
            raise AttributeError(
                "This lesson does not contain create_ui(parent).\n\n"
                "Convert the lesson to the embedded format first."
            )

        module.create_ui(content_frame)

    except Exception:
        clear_content()

        error_text = traceback.format_exc()

        error_box = CTkTextbox(
            content_frame,
            font=("Consolas", 12),
            text_color="#ff6666",
            wrap="word"
        )

        error_box.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        error_box.insert("1.0", error_text)
        error_box.configure(state="disabled")


# ==========================================
# SWITCH
# ==========================================

def toggle_view():

    if current_lesson is None:
        return

    if view_var.get():
        show_code()
    else:
        run_lesson()


# ==========================================
# OPEN LESSON
# ==========================================

def open_lesson(number):

    global current_lesson

    current_lesson = number

    home_frame.pack_forget()

    viewer_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    lesson_title.configure(
        text=f"Lesson {number}: {LESSONS[number]}"
    )

    view_var.set(True)

    show_code()


# ==========================================
# RETURN HOME
# ==========================================

def go_home():

    global current_lesson

    clear_content()

    current_lesson = None

    viewer_frame.pack_forget()

    home_frame.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=30
    )


# ==========================================
# CREATE LESSON BUTTONS
# ==========================================

for number, filename in LESSONS.items():

    button = CTkButton(
        lessons_grid,
        text=f"Lesson {number}\n{filename}",
        font=("Arial", 14, "bold"),
        corner_radius=12,
        height=100,
        command=lambda n=number: open_lesson(n)
    )

    row = (number - 1) // 4
    column = (number - 1) % 4

    button.grid(
        row=row,
        column=column,
        padx=10,
        pady=10,
        sticky="nsew"
    )


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()
