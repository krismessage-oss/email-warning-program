import tkinter as tk
from tkinter import simpledialog, messagebox
import random

root = tk.Tk()
root.withdraw()

email = simpledialog.askstring("Email Input", "Enter your email address:")

if email:
    messagebox.showinfo(
        "Email Entered",
        f"Your email address is:\n{email}"
    )

    # Wait until the user clicks OK
    messagebox.showwarning(
        "Security Alert!",
        "Your device has been hacked!"
    )

    # Create a window with random text
    prank = tk.Tk()
    prank.title("System")

    messages = [
        "Downloading secrets...",
        "Accessing camera...",
        "Uploading passwords...",
        "Scanning files...",
        "Contacting satellites...",
        "Installing 1,247 viruses...",
    ]

    label = tk.Label(prank, text="", font=("Arial", 18))
    label.pack(padx=20, pady=20)

    def change_text():
        label.config(text=random.choice(messages))
        prank.after(2000, change_text)

    change_text()
    prank.mainloop()

else:
    messagebox.showinfo(
        "Cancelled",
        "No email address was entered."
    )
