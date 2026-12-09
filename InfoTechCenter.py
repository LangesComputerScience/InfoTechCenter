
import tkinter as tk
from datetime import datetime

# ==========================================
# INFOTECHCENTER V.1.2
# AUTOMOTIVE INFOTAINMENT SYSTEM
# ==========================================

# Create main application window
window = tk.Tk()

window.title("InfoTechCenter V.1.2")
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
GREEN = "#22C55E"
YELLOW = "#FACC15"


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
boot_title.pack(pady=(90, 10))


boot_version = tk.Label(
    boot_frame,
    text="V.1.2",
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
boot_message.pack(pady=30)


# Progress bar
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

    boot_progress += 2

    bar_width = 400 * boot_progress / 100

    progress_bar.coords(
        progress_fill,
        0, 0, bar_width, 12
    )

    boot_percent.config(
        text=f"{boot_progress}%"
    )

    if boot_progress < 100:

        window.after(50, boot_system)

    else:

        boot_message.config(
            text="CHECKING SAFETY SYSTEMS..."
        )

        window.after(1500, show_seatbelt_reminder)


# ==========================================
# SEATBELT SAFETY REMINDER
# ==========================================

def show_seatbelt_reminder():

    # Clear boot screen
    boot_frame.destroy()

    # Create safety reminder screen
    safety_frame = tk.Frame(
        window,
        bg=BACKGROUND
    )
    safety_frame.pack(fill="both", expand=True)

    # System heading
    heading = tk.Label(
        safety_frame,
        text="INFOTECHCENTER",
        font=("Arial", 22, "bold"),
        fg=BLUE,
        bg=BACKGROUND
    )
    heading.pack(pady=(65, 15))

    # Safety icon
    safety_icon = tk.Label(
        safety_frame,
        text="!",
        font=("Arial", 55, "bold"),
        fg=YELLOW,
        bg=BACKGROUND
    )
    safety_icon.pack(pady=5)

    # Safety heading
    safety_title = tk.Label(
        safety_frame,
        text="SAFETY REMINDER",
        font=("Arial", 25, "bold"),
        fg=YELLOW,
        bg=BACKGROUND
    )
    safety_title.pack(pady=10)

    # Seatbelt reminder
    safety_message = tk.Label(
        safety_frame,
        text="PLEASE FASTEN YOUR SEATBELT!",
        font=("Arial", 24, "bold"),
        fg=WHITE,
        bg=BACKGROUND
    )
    safety_message.pack(pady=15)

    # Additional message
    safety_subtitle = tk.Label(
        safety_frame,
        text="Your safety is important. Enjoy the journey!",
        font=("Arial", 15),
        fg=GRAY,
        bg=BACKGROUND
    )
    safety_subtitle.pack(pady=5)

    # Continue automatically after 4 seconds
    window.after(
        4000,
        lambda: show_welcome_screen(safety_frame)
    )


# ==========================================
# LIVE CLOCK FUNCTION
# ==========================================

def update_clock():

    current_time = datetime.now()

    time_string = current_time.strftime("%I:%M:%S %p")
    date_string = current_time.strftime("%A, %B %d, %Y")

    clock_label.config(text=time_string)
    date_label.config(text=date_string)

    window.after(1000, update_clock)


# ==========================================
# WELCOME SCREEN
# ==========================================

def show_welcome_screen(previous_frame):

    # Remove safety reminder
    previous_frame.destroy()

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

    # Version
    version = tk.Label(
        welcome_frame,
        text="V.1.2",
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

    # Start clock
    update_clock()


# ==========================================
# START APPLICATION
# ==========================================

# Begin boot sequence
window.after(500, boot_system)

# Keep application running
window.mainloop()

from tkinter import messagebox
import tkintermapview
import math

# ============================================================
# INFOTECHCENTER - GASOLINE SYSTEM V1.4
# Embedded GPS Map Edition
# ============================================================

# -------------------- VEHICLE SETTINGS ----------------------

FUEL_PERCENT = 68
TANK_CAPACITY = 24.0

GALLONS_REMAINING = (FUEL_PERCENT / 100) * TANK_CAPACITY

# Simulated starting location: United Center, Chicago
START_LATITUDE = 41.8807
START_LONGITUDE = -87.6742

# -------------------- COLORS --------------------------------

BACKGROUND = "#101923"
PANEL = "#192735"
PANEL_LIGHT = "#223545"
BLUE = "#7DD3FC"
GREEN = "#4ADE80"
WHITE = "#FFFFFF"
GRAY = "#A7B5C2"
ORANGE = "#FBBF24"

# -------------------- GAS STATIONS --------------------------
# Demonstration station data.
# Prices are examples, NOT live fuel prices.
# Coordinates are approximate map locations.

stations = [
    {
        "name": "Shell - Western Avenue",
        "address": "45 N Western Ave, Chicago, IL",
        "latitude": 41.8820,
        "longitude": -87.6860,
        "price": 2.89
    },
    {
        "name": "Shell - Jackson Boulevard",
        "address": "1001 W Jackson Blvd, Chicago, IL",
        "latitude": 41.8775,
        "longitude": -87.6525,
        "price": 3.05
    },
    {
        "name": "Shell - Van Buren Street",
        "address": "1160 W Van Buren St, Chicago, IL",
        "latitude": 41.8760,
        "longitude": -87.6560,
        "price": 2.95
    }
]


# -------------------- DISTANCE CALCULATION ------------------

def calculate_distance(lat1, lon1, lat2, lon2):

    earth_radius = 3958.8

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    difference_lat = lat2 - lat1
    difference_lon = lon2 - lon1

    a = (
        math.sin(difference_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(difference_lon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return earth_radius * c


# Calculate approximate distances from United Center

for station in stations:

    station["distance"] = calculate_distance(
        START_LATITUDE,
        START_LONGITUDE,
        station["latitude"],
        station["longitude"]
    )

stations.sort(key=lambda station: station["distance"])


# -------------------- MAIN WINDOW ---------------------------

root = tk.Tk()

root.title("InfoTechCenter - Gasoline V1.4")

root.geometry("1200x800")

root.minsize(1000, 700)

root.configure(bg=BACKGROUND)


# -------------------- HEADER --------------------------------

header = tk.Frame(
    root,
    bg=BACKGROUND,
    height=75
)

header.pack(fill="x", padx=20, pady=(15, 5))

header.pack_propagate(False)

title_label = tk.Label(
    header,
    text="INFOTECHCENTER",
    font=("Arial", 24, "bold"),
    fg=BLUE,
    bg=BACKGROUND
)

title_label.pack(side="left", anchor="center")

version_label = tk.Label(
    header,
    text="GASOLINE SYSTEM V1.4",
    font=("Arial", 11, "bold"),
    fg=GRAY,
    bg=BACKGROUND
)

version_label.pack(side="right", anchor="center")


# -------------------- MAIN CONTENT -------------------------

main_frame = tk.Frame(
    root,
    bg=BACKGROUND
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

main_frame.grid_columnconfigure(0, weight=0, minsize=350)
main_frame.grid_columnconfigure(1, weight=1)
main_frame.grid_rowconfigure(0, weight=1)


# ============================================================
# LEFT PANEL - FUEL INFORMATION
# ============================================================

left_panel = tk.Frame(
    main_frame,
    bg=PANEL,
    width=350
)

left_panel.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 10)
)

left_panel.grid_propagate(False)


fuel_title = tk.Label(
    left_panel,
    text="VEHICLE FUEL STATUS",
    font=("Arial", 15, "bold"),
    fg=WHITE,
    bg=PANEL
)

fuel_title.pack(pady=(20, 10))


# -------------------- FUEL GAUGE ----------------------------

gauge_canvas = tk.Canvas(
    left_panel,
    width=300,
    height=190,
    bg=PANEL,
    highlightthickness=0
)

gauge_canvas.pack(pady=5)

# Background gauge arc

gauge_canvas.create_arc(
    30, 20, 270, 260,
    start=0,
    extent=180,
    style="arc",
    outline=PANEL_LIGHT,
    width=22
)

# Fuel level arc

gauge_canvas.create_arc(
    30, 20, 270, 260,
    start=0,
    extent=180 * (FUEL_PERCENT / 100),
    style="arc",
    outline=GREEN,
    width=22
)

# Fuel percentage

gauge_canvas.create_text(
    150,
    105,
    text=f"{FUEL_PERCENT}%",
    font=("Arial", 34, "bold"),
    fill=WHITE
)

gauge_canvas.create_text(
    150,
    145,
    text="FUEL LEVEL",
    font=("Arial", 11, "bold"),
    fill=GRAY
)


# -------------------- GALLONS REMAINING --------------------

gallons_label = tk.Label(
    left_panel,
    text=f"{GALLONS_REMAINING:.2f} GALLONS",
    font=("Arial", 21, "bold"),
    fg=GREEN,
    bg=PANEL
)

gallons_label.pack(pady=(0, 5))


tank_label = tk.Label(
    left_panel,
    text=f"Tank Capacity: {TANK_CAPACITY:.1f} Gallons",
    font=("Arial", 11),
    fg=GRAY,
    bg=PANEL
)

tank_label.pack(pady=5)


# -------------------- LOCATION INFORMATION -----------------

location_title = tk.Label(
    left_panel,
    text="SIMULATED VEHICLE LOCATION",
    font=("Arial", 12, "bold"),
    fg=BLUE,
    bg=PANEL
)

location_title.pack(pady=(25, 5))


location_label = tk.Label(
    left_panel,
    text="United Center\nChicago, Illinois",
    font=("Arial", 12),
    fg=WHITE,
    bg=PANEL,
    justify="center"
)

location_label.pack(pady=5)


# -------------------- STATION LIST -------------------------

station_title = tk.Label(
    left_panel,
    text="NEARBY GAS STATIONS",
    font=("Arial", 13, "bold"),
    fg=WHITE,
    bg=PANEL
)

station_title.pack(pady=(20, 10))


station_buttons = []


# -------------------- MAP REFERENCES -----------------------

map_widget = None


def center_on_station(station):

    map_widget.set_position(
        station["latitude"],
        station["longitude"]
    )

    map_widget.set_zoom(16)


# Create station information buttons

for station in stations:

    station_frame = tk.Frame(
        left_panel,
        bg=PANEL_LIGHT,
        padx=8,
        pady=7
    )

    station_frame.pack(
        fill="x",
        padx=12,
        pady=4
    )

    station_name = tk.Label(
        station_frame,
        text=station["name"],
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=PANEL_LIGHT,
        anchor="w"
    )

    station_name.pack(fill="x")

    station_details = tk.Label(
        station_frame,
        text=(
            f"{station['distance']:.2f} miles away"
            f"   |   ${station['price']:.2f}/gal"
        ),
        font=("Arial", 9),
        fg=GREEN,
        bg=PANEL_LIGHT,
        anchor="w"
    )

    station_details.pack(fill="x")

    station_button = tk.Button(
        station_frame,
        text="CENTER MAP ON STATION",
        font=("Arial", 8, "bold"),
        fg=BACKGROUND,
        bg=BLUE,
        activebackground=GREEN,
        relief="flat",
        cursor="hand2",
        command=lambda s=station: center_on_station(s)
    )

    station_button.pack(
        fill="x",
        pady=(6, 0)
    )

    station_buttons.append(station_button)


# ============================================================
# RIGHT PANEL - EMBEDDED GPS MAP
# ============================================================

right_panel = tk.Frame(
    main_frame,
    bg=PANEL
)

right_panel.grid(
    row=0,
    column=1,
    sticky="nsew"
)

right_panel.grid_rowconfigure(1, weight=1)
right_panel.grid_columnconfigure(0, weight=1)


map_title = tk.Label(
    right_panel,
    text="INFOTECHCENTER GPS NAVIGATION",
    font=("Arial", 15, "bold"),
    fg=BLUE,
    bg=PANEL
)

map_title.grid(
    row=0,
    column=0,
    sticky="w",
    padx=15,
    pady=15
)


# -------------------- EMBEDDED MAP -------------------------

map_widget = tkintermapview.TkinterMapView(
    right_panel,
    corner_radius=0
)

map_widget.grid(
    row=1,
    column=0,
    sticky="nsew",
    padx=10,
    pady=(0, 10)
)

# Set simulated starting position

map_widget.set_position(
    START_LATITUDE,
    START_LONGITUDE
)

map_widget.set_zoom(14)


# -------------------- VEHICLE MARKER -----------------------

map_widget.set_marker(
    START_LATITUDE,
    START_LONGITUDE,
    text="YOUR VEHICLE - UNITED CENTER"
)


# -------------------- GAS STATION MARKERS ------------------

for station in stations:

    map_widget.set_marker(
        station["latitude"],
        station["longitude"],
        text=(
            f"{station['name']}\n"
            f"${station['price']:.2f}/gallon"
        )
    )


# -------------------- MAP CONTROLS -------------------------

map_controls = tk.Frame(
    right_panel,
    bg=PANEL
)

map_controls.grid(
    row=2,
    column=0,
    sticky="ew",
    padx=10,
    pady=(0, 10)
)

map_controls.grid_columnconfigure(0, weight=1)


def return_to_vehicle():

    map_widget.set_position(
        START_LATITUDE,
        START_LONGITUDE
    )

    map_widget.set_zoom(14)


vehicle_button = tk.Button(
    map_controls,
    text="RETURN TO VEHICLE",
    font=("Arial", 10, "bold"),
    fg=BACKGROUND,
    bg=BLUE,
    activebackground=GREEN,
    relief="flat",
    cursor="hand2",
    command=return_to_vehicle
)

vehicle_button.pack(
    side="left",
    padx=5,
    pady=5
)


zoom_in_button = tk.Button(
    map_controls,
    text="ZOOM IN +",
    font=("Arial", 10, "bold"),
    fg=BACKGROUND,
    bg=GREEN,
    relief="flat",
    cursor="hand2",
    command=lambda: map_widget.set_zoom(
        map_widget.zoom + 1
    )
)

zoom_in_button.pack(
    side="left",
    padx=5,
    pady=5
)


zoom_out_button = tk.Button(
    map_controls,
    text="ZOOM OUT -",
    font=("Arial", 10, "bold"),
    fg=BACKGROUND,
    bg=ORANGE,
    relief="flat",
    cursor="hand2",
    command=lambda: map_widget.set_zoom(
        map_widget.zoom - 1
    )
)

zoom_out_button.pack(
    side="left",
    padx=5,
    pady=5
)


# -------------------- FOOTER --------------------------------

footer = tk.Label(
    root,
    text=(
        "GPS SIMULATION MODE | "
        "Starting Location: United Center, Chicago, IL | "
        "Fuel Prices Are Demonstration Data"
    ),
    font=("Arial", 9),
    fg=GRAY,
    bg=BACKGROUND
)

footer.pack(
    fill="x",
    pady=(0, 10)
)


# -------------------- START APPLICATION --------------------

root.mainloop()

