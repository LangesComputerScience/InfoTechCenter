
import tkinter as tk
import math

# -----------------------------------------
# INFOTECHCENTER V1.2
# GASOLINE BRANCH - FUEL INFORMATION
# -----------------------------------------

window = tk.Tk()
window.title("InfoTechCenter V1.2 - Gasoline")
window.geometry("800x520")
window.resizable(False, False)
window.configure(bg="#101923")

# -----------------------------------------
# COLORS
# -----------------------------------------

BACKGROUND = "#101923"
BLUE = "#7DD3FC"
WHITE = "#FFFFFF"
GRAY = "#94A3B8"
DARK_GRAY = "#344454"
GREEN = "#4ADE80"

# -----------------------------------------
# FUEL INFORMATION
# -----------------------------------------

fuel_level = 68
tank_capacity = 24.0

# Calculate estimated gallons remaining
gallons_remaining = (fuel_level / 100) * tank_capacity

# -----------------------------------------
# HEADER
# -----------------------------------------

header = tk.Label(
    window,
    text="INFOTECHCENTER",
    font=("Arial", 22, "bold"),
    fg=WHITE,
    bg=BACKGROUND
)
header.pack(pady=(12, 0))

version = tk.Label(
    window,
    text="V1.2  |  GASOLINE SYSTEM",
    font=("Arial", 10),
    fg=BLUE,
    bg=BACKGROUND
)
version.pack(pady=(0, 8))

# -----------------------------------------
# STATUS MESSAGE
# -----------------------------------------

status = tk.Label(
    window,
    text="CHECKING FUEL LEVEL...",
    font=("Arial", 12, "bold"),
    fg=BLUE,
    bg=BACKGROUND
)
status.pack(pady=5)

# -----------------------------------------
# FUEL GAUGE
# -----------------------------------------

gauge = tk.Canvas(
    window,
    width=800,
    height=250,
    bg=BACKGROUND,
    highlightthickness=0
)
gauge.pack()

center_x = 400
center_y = 215
radius = 155

# Background gauge arc
gauge.create_arc(
    center_x - radius,
    center_y - radius,
    center_x + radius,
    center_y + radius,
    start=0,
    extent=180,
    style="arc",
    outline=DARK_GRAY,
    width=18
)

# Fuel level arc
gauge.create_arc(
    center_x - radius,
    center_y - radius,
    center_x + radius,
    center_y + radius,
    start=0,
    extent=180 * fuel_level / 100,
    style="arc",
    outline=BLUE,
    width=18
)

# Gauge tick marks
for i in range(0, 11):

    percentage = i * 10
    angle = math.radians(180 - percentage * 1.8)

    outer_radius = radius - 18
    inner_radius = radius - 35

    x1 = center_x + outer_radius * math.cos(angle)
    y1 = center_y - outer_radius * math.sin(angle)

    x2 = center_x + inner_radius * math.cos(angle)
    y2 = center_y - inner_radius * math.sin(angle)

    gauge.create_line(
        x1, y1, x2, y2,
        fill=GRAY,
        width=2
    )

# Empty and full labels
gauge.create_text(
    center_x - 180,
    center_y + 12,
    text="E",
    font=("Arial", 17, "bold"),
    fill=GRAY
)

gauge.create_text(
    center_x + 180,
    center_y + 12,
    text="F",
    font=("Arial", 17, "bold"),
    fill=GRAY
)

# Fuel percentage
gauge.create_text(
    center_x,
    center_y - 65,
    text=f"{fuel_level}%",
    font=("Arial", 42, "bold"),
    fill=WHITE
)

gauge.create_text(
    center_x,
    center_y - 25,
    text="FUEL LEVEL",
    font=("Arial", 12),
    fill=GRAY
)

# Gauge needle
needle_angle = math.radians(180 - fuel_level * 1.8)

needle_length = 110

needle_x = center_x + needle_length * math.cos(needle_angle)
needle_y = center_y - needle_length * math.sin(needle_angle)

gauge.create_line(
    center_x,
    center_y,
    needle_x,
    needle_y,
    fill=WHITE,
    width=4
)

# Needle center
gauge.create_oval(
    center_x - 9,
    center_y - 9,
    center_x + 9,
    center_y + 9,
    fill=BLUE,
    outline=WHITE,
    width=2
)

# -----------------------------------------
# FUEL INFORMATION DISPLAY
# -----------------------------------------

info_frame = tk.Frame(
    window,
    bg=BACKGROUND
)
info_frame.pack(pady=(0, 5))

# Tank capacity
capacity_label = tk.Label(
    info_frame,
    text=f"TANK CAPACITY: {tank_capacity:.1f} GALLONS",
    font=("Arial", 11, "bold"),
    fg=GRAY,
    bg=BACKGROUND
)
capacity_label.pack()

# Estimated gallons remaining
remaining_label = tk.Label(
    info_frame,
    text=f"ESTIMATED FUEL REMAINING: {gallons_remaining:.2f} GALLONS",
    font=("Arial", 15, "bold"),
    fg=GREEN,
    bg=BACKGROUND
)
remaining_label.pack(pady=5)

# Fuel condition
fuel_status = tk.Label(
    info_frame,
    text="FUEL STATUS: GOOD",
    font=("Arial", 11, "bold"),
    fg=GREEN,
    bg=BACKGROUND
)
fuel_status.pack()

# -----------------------------------------
# EXIT BUTTON
# -----------------------------------------

exit_button = tk.Button(
    window,
    text="EXIT",
    font=("Arial", 10, "bold"),
    fg=BACKGROUND,
    bg=BLUE,
    activebackground=WHITE,
    activeforeground=BACKGROUND,
    relief="flat",
    width=12,
    command=window.destroy
)
exit_button.pack(pady=8)

# -----------------------------------------
# FUEL CHECK COMPLETE
# -----------------------------------------

def complete_fuel_check():
    status.config(
        text="FUEL LEVEL CHECK COMPLETE"
    )

window.after(1800, complete_fuel_check)

# -----------------------------------------
# START PROGRAM
# -----------------------------------------

window.mainloop()
