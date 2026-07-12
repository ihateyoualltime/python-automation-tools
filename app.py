import tkinter as tk
from tkinter import filedialog, messagebox

from tools.cleaner import clean_temp_files
from tools.password_generator import generate_password
from tools.file_organizer import organize_files
from tools.system_info import show_system_info



BG = "#050505"
CARD = "#0b0b0b"

BUTTON = "#171717"
BUTTON_HOVER = "#222222"

TEXT = "#ffffff"
GRAY = "#a1a1aa"

BLUE = "#2563eb"



class AutomationApp:


    def __init__(self, root):

        self.root = root

        self.root.title(
            "~/ihateyoualltime Tools"
        )

        self.root.geometry(
            "520x650"
        )

        self.root.resizable(
            False,
            False
        )

        self.root.configure(
            bg=BG
        )

        self.create_ui()



    def create_ui(self):

        card = tk.Frame(
            self.root,
            bg=CARD
        )

        card.pack(
            padx=35,
            pady=35,
            fill="both",
            expand=True
        )


        title = tk.Label(
            card,
            text="~/ihateyoualltime",
            font=(
                "Consolas",
                24,
                "bold"
            ),
            fg=TEXT,
            bg=CARD
        )

        title.pack(
            pady=(40,10)
        )


        subtitle = tk.Label(
            card,
            text="Automation Toolkit",
            font=(
                "Arial",
                12
            ),
            fg=GRAY,
            bg=CARD
        )

        subtitle.pack()


        version = tk.Label(
            card,
            text="v1.0.0",
            font=(
                "Consolas",
                10
            ),
            fg="#666666",
            bg=CARD
        )

        version.pack(
            pady=5
        )


        self.create_button(
            card,
            "Clean Temporary Files",
            self.cleaner
        )


        self.create_button(
            card,
            "Generate Password",
            self.password
        )


        self.create_button(
            card,
            "Organize Files",
            self.organizer
        )


        self.create_button(
            card,
            "System Information",
            self.system
        )


        status = tk.Label(
            card,
            text="● Ready",
            font=(
                "Consolas",
                11
            ),
            fg="#22c55e",
            bg=CARD
        )

        status.pack(
            pady=40
        )



    def create_button(
        self,
        parent,
        text,
        command
    ):


        button = tk.Button(
            parent,
            text=text,
            command=command,
            width=30,
            height=2,
            font=(
                "Arial",
                11,
                "bold"
            ),
            bg=BUTTON,
            fg=TEXT,
            activebackground=BLUE,
            activeforeground=TEXT,
            relief="flat",
            borderwidth=0,
            cursor="hand2"
        )


        button.pack(
            pady=10
        )


        button.bind(
            "<Enter>",
            lambda e:
            button.config(
                bg=BUTTON_HOVER
            )
        )


        button.bind(
            "<Leave>",
            lambda e:
            button.config(
                bg=BUTTON
            )
        )



    def cleaner(self):

        clean_temp_files()

        messagebox.showinfo(
            "Cleaner",
            "Temporary files cleaned successfully."
        )



    def password(self):

        password = generate_password(
            length=16
        )


        window = tk.Toplevel(
            self.root
        )

        window.title(
            "Generated Password"
        )

        window.geometry(
            "400x220"
        )

        window.configure(
            bg=BG
        )


        label = tk.Label(
            window,
            text="Generated password",
            fg=GRAY,
            bg=BG,
            font=(
                "Arial",
                12
            )
        )

        label.pack(
            pady=20
        )


        entry = tk.Entry(
            window,
            font=(
                "Consolas",
                16
            ),
            justify="center",
            bg="#171717",
            fg=TEXT,
            insertbackground=TEXT
        )


        entry.pack(
            padx=30,
            fill="x"
        )


        entry.insert(
            0,
            password
        )


        def copy_password():

            self.root.clipboard_clear()

            self.root.clipboard_append(
                password
            )

            messagebox.showinfo(
                "Copied",
                "Password copied."
            )


        copy_button = tk.Button(
            window,
            text="Copy",
            command=copy_password,
            bg=BUTTON,
            fg=TEXT,
            width=20,
            height=2,
            relief="flat",
            cursor="hand2"
        )

        copy_button.pack(
            pady=25
        )



    def organizer(self):

        folder = filedialog.askdirectory()


        if folder:

            amount = organize_files(
                folder
            )

            messagebox.showinfo(
                "Organizer",
                f"Organized files: {amount}"
            )



    def system(self):

        info = show_system_info()


        window = tk.Toplevel(
            self.root
        )

        window.title(
            "System Information"
        )

        window.geometry(
            "500x500"
        )

        window.configure(
            bg=BG
        )


        text = tk.Text(
            window,
            bg=CARD,
            fg=TEXT,
            font=(
                "Consolas",
                11
            ),
            relief="flat",
            padx=20,
            pady=20
        )


        text.pack(
            padx=20,
            pady=20,
            fill="both",
            expand=True
        )


        text.insert(
            "1.0",
            info
        )


        text.config(
            state="disabled"
        )



if __name__ == "__main__":

    root = tk.Tk()

    app = AutomationApp(
        root
    )

    root.mainloop()