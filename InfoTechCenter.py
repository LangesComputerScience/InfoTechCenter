
import tkinter as tk
import math

# -----------------------------------------
# INFOTECHCENTER V1.3.1
# GASOLINE SYSTEM
# -----------------------------------------

window = tk.Tk()
window.title("InfoTechCenter V1.3.1 - Gasoline")
window.geometry("800x700")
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
CARD_COLOR = "#1C2A39"

# -----------------------------------------
# FUEL INFORMATION
# -----------------------------------------

fuel_level = 68
tank_capacity = 24.0

gallons_remaining = (fuel_level / 100) * tank_capacity

# -----------------------------------------
# SIMULATED LOCATION
# UNITED CENTER - CHICAGO
# -----------------------------------------

location_name = "United Center, Chicago, IL"

user_latitude = 41.8807
user_longitude = -87.6742

search_radius = 10

fuel_type = "Regular Unleaded (87 Octane)"

# -----------------------------------------
# ACTUAL GAS STATION LOCATIONS
# Coordinates from station listings.
# Prices remain demonstration values.
# -----------------------------------------

stations = [
    {
        "name": "Shell - Western Avenue",
        "address": "45 N Western Ave, Chicago, IL",
        "latitude": 41.882355,
        "longitude": -87.686101,
        "price": 2.89
    },
    {
        "name": "Shell - Van Buren Street",
        "address": "1160 W Van Buren St, Chicago, IL",
        "latitude": 41.876798,
        "longitude": -87.656787,
        "price": 2.95
    },
    {
        "name": "Shell - Jackson Boulevard",
        "address": "1001 W Jackson Blvd, Chicago, IL",
        "latitude": 41.877655,
        "longitude": -87.652139,
        "price": 3.05
    }
]

# -----------------------------------------
# DISTANCE CALCULATION
# HAVERSINE FORMULA
# -----------------------------------------

def calculate_distance(lat1, lon1, lat2, lon2):

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    earth_radius = 3958.8

    return earth_radius * c


# Calculate distance for each station
for station in stations:

    station["distance"] = calculate_distance(
        user_latitude,
        user_longitude,
        station["latitude"],
        station["longitude"]
    )

# Sort closest to farthest
stations.sort(key=lambda station: station["distance"])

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

header.pack(pady=(10, 0))

version = tk.Label(
    window,
    text="V1.3.1 | GASOLINE SYSTEM",
    font=("Arial", 10),
    fg=BLUE,
    bg=BACKGROUND
)

version.pack(pady=(0, 5))

# -----------------------------------------
# FUEL STATUS
# -----------------------------------------

status = tk.Label(
    window,
    text="FUEL LEVEL CHECK COMPLETE",
    font=("Arial", 11, "bold"),
    fg=BLUE,
    bg=BACKGROUND
)

status.pack(pady=3)

# -----------------------------------------
# FUEL GAUGE
# -----------------------------------------

gauge = tk.Canvas(
    window,
    width=800,
    height=215,
    bg=BACKGROUND,
    highlightthickness=0
)

gauge.pack()

center_x = 400
center_y = 185
radius = 150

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
for i in range(11):

    percentage = i * 10

    angle = math.radians(
        180 - percentage * 1.8
    )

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

# Empty and Full labels
gauge.create_text(
    center_x - 175,
    center_y + 12,
    text="E",
    font=("Arial", 16, "bold"),
    fill=GRAY
)

gauge.create_text(
    center_x + 175,
    center_y + 12,
    text="F",
    font=("Arial", 16, "bold"),
    fill=GRAY
)

# Fuel percentage
gauge.create_text(
    center_x,
    center_y - 55,
    text=f"{fuel_level}%",
    font=("Arial", 38, "bold"),
    fill=WHITE
)

gauge.create_text(
    center_x,
    center_y - 18,
    text="FUEL LEVEL",
    font=("Arial", 11),
    fill=GRAY
)

# Gauge needle
needle_angle = math.radians(
    180 - fuel_level * 1.8
)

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
    center_x - 8,
    center_y - 8,
    center_x + 8,
    center_y + 8,
    fill=BLUE,
    outline=WHITE,
    width=2
)

# -----------------------------------------
# FUEL INFORMATION
# -----------------------------------------

fuel_info = tk.Label(
    window,
    text=(
        f"TANK CAPACITY: {tank_capacity:.1f} GAL"
        f"     |     "
        f"ESTIMATED REMAINING: {gallons_remaining:.2f} GAL"
    ),
    font=("Arial", 11, "bold"),
    fg=GREEN,
    bg=BACKGROUND
)

fuel_info.pack(pady=(0, 8))

# -----------------------------------------
# GAS STATION LOCATOR
# -----------------------------------------

station_title = tk.Label(
    window,
    text="NEAREST GAS STATIONS",
    font=("Arial", 14, "bold"),
    fg=WHITE,
    bg=BACKGROUND
)

station_title.pack(pady=4)

location_label = tk.Label(
    window,
    text=f"SEARCHING NEAR: {location_name}",
    font=("Arial", 10),
    fg=BLUE,
    bg=BACKGROUND
)

location_label.pack()

radius_label = tk.Label(
    window,
    text=f"SEARCH RADIUS: {search_radius} MILES",
    font=("Arial", 9),
    fg=GRAY,
    bg=BACKGROUND
)

radius_label.pack(pady=(0, 5))

# -----------------------------------------
# STATION RESULTS
# -----------------------------------------

results_frame = tk.Frame(
    window,
    bg=BACKGROUND
)

results_frame.pack(fill="x", padx=55)

for index, station in enumerate(stations):

    # Station card
    station_frame = tk.Frame(
        results_frame,
        bg=CARD_COLOR,
        padx=10,
        pady=5
    )

    station_frame.pack(fill="x", pady=3)

    # Station name
    name_label = tk.Label(
        station_frame,
        text=station["name"],
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=CARD_COLOR
    )

    name_label.pack(side="left")

    # Distance and demonstration price
    details_label = tk.Label(
        station_frame,
        text=(
            f"{station['distance']:.2f} mi"
            f"     |     "
            f"${station['price']:.2f}/gal*"
        ),
        font=("Arial", 10, "bold"),
        fg=GREEN if index == 0 else BLUE,
        bg=CARD_COLOR
    )

    details_label.pack(side="right")

# -----------------------------------------
# DATA DISCLAIMER
# -----------------------------------------

data_label = tk.Label(
    window,
    text="* DEMONSTRATION PRICES - NOT LIVE PUMP PRICES",
    font=("Arial", 9, "bold"),
    fg=GRAY,
    bg=BACKGROUND
)

data_label.pack(pady=7)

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
    relief="flat",
    width=12,
    command=window.destroy
)

exit_button.pack(pady=5)

# -----------------------------------------
# START PROGRAM
# -----------------------------------------

window.mainloop()
