
import tkinter as tk
from tkinter import messagebox

# ==========================================
# LANGE MOBILE - PASSENGER WELCOME SYSTEM
# ==========================================

# Create the main application window
window = tk.Tk()

# Window settings
window.title("Lange Mobile - Welcome Screen")
window.geometry("800x480")
window.configure(bg="#101923")

# Prevent window resizing
window.resizable(False, False)


# ==========================================
# WELCOME SCREEN
# ==========================================

# Main heading
title = tk.Label(
    window,
    text="LANGE MOBILE",
    font=("Arial", 16, "bold"),
    fg="#7DD3FC",
    bg="#101923"
)
title.pack(pady=(25, 5))


# Welcome message
welcome = tk.Label(
    window,
    text="WELCOME ABOARD!",
    font=("Arial", 34, "bold"),
    fg="white",
    bg="#101923"
)
welcome.pack(pady=20)


# Vehicle name
vehicle = tk.Label(
    window,
    text="Brad's Ride",
    font=("Arial", 24),
    fg="#7DD3FC",
    bg="#101923"
)
vehicle.pack(pady=5)


# Passenger instructions
instructions = tk.Label(
    window,
    text="Please enter your name below:",
    font=("Arial", 16),
    fg="white",
    bg="#101923"
)
instructions.pack(pady=(25, 10))


# ==========================================
# PASSENGER NAME INPUT
# ==========================================

# Create an input field
name_entry = tk.Entry(
    window,
    font=("Arial", 18),
    justify="center",
    width=25
)
name_entry.pack(pady=10)


# ==========================================
# WELCOME BUTTON FUNCTION
# ==========================================

def welcome_passenger():

    # Get the passenger's name
    passenger_name = name_entry.get().strip()

    # Check whether a name was entered
    if passenger_name == "":
        messagebox.showwarning(
            "Missing Name",
            "Please enter your name!"
        )
        return

    # Display personalized welcome
    messagebox.showinfo(
        "Welcome!",
        f"Welcome aboard, {passenger_name}!\n\n"
        "We're glad you're riding with us.\n"
        "Sit back, relax, and enjoy the ride!"
    )


# ==========================================
# BUTTONS
# ==========================================

# Welcome button
welcome_button = tk.Button(
    window,
    text="WELCOME",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#1677A8",
    activebackground="#2196C8",
    activeforeground="white",
    width=15,
    command=welcome_passenger
)
welcome_button.pack(pady=15)


# Exit button
exit_button = tk.Button(
    window,
    text="EXIT",
    font=("Arial", 12),
    fg="white",
    bg="#344454",
    activebackground="#455A70",
    activeforeground="white",
    width=10,
    command=window.destroy
)
exit_button.pack(pady=5)


# ==========================================
# START APPLICATION
# ==========================================

# Keep the application window running
window.mainloop()

