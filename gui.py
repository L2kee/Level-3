import tkinter as tk
from tkinter import messagebox

from organizer import run_organizer


def dry_run():
    run_organizer(dry_run=True)
    messagebox.showinfo(
        "Dry Run Complete",
        "Preview finished. Check terminal and logs."
    )


def organize():
    run_organizer(dry_run=False)
    messagebox.showinfo(
        "Complete",
        "Files organized successfully."
    )


root = tk.Tk()
root.title("Smart File Organizer")
root.geometry("400x250")

title = tk.Label(
    root,
    text="Smart File Organizer",
    font=("Arial", 16, "bold")
)
title.pack(pady=20)

dry_button = tk.Button(
    root,
    text="Dry Run",
    width=20,
    command=dry_run
)
dry_button.pack(pady=10)

organize_button = tk.Button(
    root,
    text="Organize Files",
    width=20,
    command=organize
)
organize_button.pack(pady=10)

root.mainloop()
