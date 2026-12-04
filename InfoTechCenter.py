
import tkinter as tk
from datetime import datetime

# ==========================================
# INFOTECHCENTER V.1.1
# AUTOMOTIVE WELCOME SYSTEM
# ==========================================

# Create the main application window
window = tk.Tk()

window.title("InfoTechCenter V.1.1")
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

    # Update clock every second
    window.after(1000, update_clock)


# ==========================================
# APPLICATION HEADING
# ==========================================

title = tk.Label(
    window,
    text="INFOTECHCENTER",
    font=("Arial", 16, "bold"),
    fg="#7DD3FC",
    bg="#101923"
)
title.pack(pady=(35, 5))


# ==========================================
# VERSION NUMBER
# ==========================================

version = tk.Label(
    window,
    text="V.1.1",
    font=("Arial", 12),
    fg="#94A3B8",
    bg="#101923"
)
version.pack(pady=2)


# ==========================================
# CLOCK DISPLAY
# ==========================================

clock_label = tk.Label(
    window,
    text="",
    font=("Arial", 38, "bold"),
    fg="#7DD3FC",
    bg="#101923"
)
clock_label.pack(pady=15)


# Date display
date_label = tk.Label(
    window,
    text="",
    font=("Arial", 15),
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
    font=("Arial", 36, "bold"),
    fg="white",
    bg="#101923"
)
welcome.pack(pady=35)


# Welcome subtitle
message = tk.Label(
    window,
    text="We're glad you're here. Enjoy the journey!",
    font=("Arial", 17),
    fg="#7DD3FC",
    bg="#101923"
)
message.pack(pady=5)


# ==========================================
# EXIT BUTTON
# ==========================================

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
exit_button.pack(side="bottom", pady=20)


# ==========================================
# START APPLICATION
# ==========================================

window.mainloop()
