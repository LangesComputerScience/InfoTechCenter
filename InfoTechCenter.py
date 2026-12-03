
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ==========================================
# LANGE MOBILE - PASSENGER WELCOME SYSTEM
# ==========================================

# Create the main application window
window = tk.Tk()

window.title("Lange Mobile - Welcome Screen")
window.geometry("800x480")
window.configure(bg="#101923")
window.resizable(False, False)


# ==========================================
# LIVE CLOCK FUNCTION
# ==========================================

def update_clock():

    # Get the current date and time
    current_time = datetime.now()

    # Format the time (12-hour format)
    time_string = current_time.strftime("%I:%M:%S %p")

    # Format the date
    date_string = current_time.strftime("%A, %B %d, %Y")

    # Update the clock labels
    clock_label.config(text=time_string)
    date_label.config(text=date_string)

    # Run this function again after 1000 milliseconds
    window.after(1000, update_clock)


# ==========================================
# WELCOME SCREEN
# ==========================================

# Application heading
title = tk.Label(
    window,
    text="LANGE MOBILE",
    font=("Arial", 16, "bold"),
    fg="#7DD3FC",
    bg="#101923"
)
title.pack(pady=(20, 5))


# ==========================================
# CLOCK DISPLAY
# ==========================================

# Time display
clock_label = tk.Label(
    window,
    text="",
    font=("Arial", 32, "bold"),
    fg="#7DD3FC",
    bg="#101923"
)
clock_label.pack(pady=5)


# Date display
date_label = tk.Label(
    window,
    text="",
    font=("Arial", 14),
    fg="white",
    bg="#101923"
)
date_label.pack(pady=5)


# Start the clock
update_clock()


# ==========================================
# WELCOME MESSAGE
# ==========================================

welcome = tk.Label(
    window,
    text="WELCOME ABOARD!",
    font=("Arial", 34, "bold"),
    fg="white",
    bg="#101923"
)
welcome.pack(pady=15)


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
instructions.pack(pady=(15, 5))


# ==========================================
# PASSENGER NAME INPUT
# ==========================================

name_entry = tk.Entry(
    window,
    font=("Arial", 18),
    justify="center",
    width=25
)
name_entry.pack(pady=5)


# ==========================================
# WELCOME BUTTON FUNCTION
# ==========================================

def welcome_passenger():

    # Get passenger's name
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
welcome_button.pack(pady=10)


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

window.mainloop()
