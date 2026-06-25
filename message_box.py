import tkinter as tk
from tkinter import simpledialog, messagebox

root = tk.Tk()
root.withdraw()  # Hide the main window

# Ask for email address
email = simpledialog.askstring("Email Input", "Enter your email address:")

if email:
    # Display the entered email
    messagebox.showinfo(
        "Email Entered",
        f"Your email address is:\n{email}"
    )

    # Show the warning message
    messagebox.showwarning(
        "Security Alert!",
        "Your device has been hacked!"
    )
else:
    messagebox.showinfo(
        "Cancelled",
        "No email address was entered."
    )

root.destroy()