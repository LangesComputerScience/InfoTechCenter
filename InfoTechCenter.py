
import tkinter as tk
from datetime import datetime

# ==========================================
# INFOTECHCENTER V.1.1
# AUTOMOTIVE INFOTAINMENT SYSTEM
# ==========================================

# Create main application window
window = tk.Tk()

window.title("InfoTechCenter V.1.1")
window.geometry("800x480")
window.configure(bg="#101923")
window.resizable(False, False)


# ==========================================
# SYSTEM COLORS
# ==========================================

BACKGROUND = "#101923"
BLUE = "#7DD3FC"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"


# ==========================================
# SYSTEM BOOT SCREEN
# ==========================================

boot_frame = tk.Frame(
    window,
    bg=BACKGROUND
)
boot_frame.pack(fill="both", expand=True)


boot_title = tk.Label(
    boot_frame,
    text="INFOTECHCENTER",
    font=("Arial", 28, "bold"),
    fg=BLUE,
    bg=BACKGROUND
)
boot_title.pack(pady=(110, 10))


boot_version = tk.Label(
    boot_frame,
    text="V.1.1",
    font=("Arial", 14),
    fg=GRAY,
    bg=BACKGROUND
)
boot_version.pack(pady=5)


boot_message = tk.Label(
    boot_frame,
    text="SYSTEM BOOTING UP...",
    font=("Arial", 18, "bold"),
    fg=WHITE,
    bg=BACKGROUND
)
boot_message.pack(pady=35)


# Boot progress bar
progress_bar = tk.Canvas(
    boot_frame,
    width=400,
    height=12,
    bg="#344454",
    highlightthickness=0
)
progress_bar.pack()

progress_fill = progress_bar.create_rectangle(
    0, 0, 0, 12,
    fill=BLUE,
    outline=""
)


boot_percent = tk.Label(
    boot_frame,
    text="0%",
    font=("Arial", 12),
    fg=BLUE,
    bg=BACKGROUND
)
boot_percent.pack(pady=15)


# ==========================================
# BOOT ANIMATION
# ==========================================

boot_progress = 0

def boot_system():

    global boot_progress

    # Increase boot progress
    boot_progress += 2

    # Calculate progress bar width
    bar_width = 400 * boot_progress / 100

    progress_bar.coords(
        progress_fill,
        0, 0, bar_width, 12
    )

    # Update percentage
    boot_percent.config(
        text=f"{boot_progress}%"
    )

    # Check whether boot is complete
    if boot_progress < 100:

        window.after(50, boot_system)

    else:

        # Wait briefly before showing welcome screen
        window.after(500, show_welcome_screen)


# ==========================================
# LIVE CLOCK FUNCTION
# ==========================================

def update_clock():

    current_time = datetime.now()

    time_string = current_time.strftime("%I:%M:%S %p")
    date_string = current_time.strftime("%A, %B %d, %Y")

    clock_label.config(text=time_string)
    date_label.config(text=date_string)

    # Update every second
    window.after(1000, update_clock)


# ==========================================
# WELCOME SCREEN
# ==========================================

def show_welcome_screen():

    # Remove boot screen
    boot_frame.destroy()

    # Create welcome screen
    welcome_frame = tk.Frame(
        window,
        bg=BACKGROUND
    )
    welcome_frame.pack(fill="both", expand=True)

    # Application heading
    title = tk.Label(
        welcome_frame,
        text="INFOTECHCENTER",
        font=("Arial", 16, "bold"),
        fg=BLUE,
        bg=BACKGROUND
    )
    title.pack(pady=(25, 5))

    # Version number
    version = tk.Label(
        welcome_frame,
        text="V.1.1",
        font=("Arial", 12),
        fg=GRAY,
        bg=BACKGROUND
    )
    version.pack(pady=2)

    # Clock display
    global clock_label

    clock_label = tk.Label(
        welcome_frame,
        text="",
        font=("Arial", 38, "bold"),
        fg=BLUE,
        bg=BACKGROUND
    )
    clock_label.pack(pady=15)

    # Date display
    global date_label

    date_label = tk.Label(
        welcome_frame,
        text="",
        font=("Arial", 15),
        fg=WHITE,
        bg=BACKGROUND
    )
    date_label.pack(pady=5)

    # Welcome message
    welcome = tk.Label(
        welcome_frame,
        text="WELCOME ABOARD!",
        font=("Arial", 36, "bold"),
        fg=WHITE,
        bg=BACKGROUND
    )
    welcome.pack(pady=35)

    # Welcome subtitle
    message = tk.Label(
        welcome_frame,
        text="We're glad you're here. Enjoy the journey!",
        font=("Arial", 17),
        fg=BLUE,
        bg=BACKGROUND
    )
    message.pack(pady=5)

    # Exit button
    exit_button = tk.Button(
        welcome_frame,
        text="EXIT",
        font=("Arial", 12),
        fg=WHITE,
        bg="#344454",
        activebackground="#455A70",
        activeforeground=WHITE,
        width=10,
        command=window.destroy
    )
    exit_button.pack(side="bottom", pady=20)

    # Start live clock
    update_clock()


# ==========================================
# START SYSTEM
# ==========================================

# Begin boot sequence
window.after(500, boot_system)

# Keep application running
window.mainloop()
