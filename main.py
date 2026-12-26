import customtkinter as ctk
from tkinter import filedialog
from PIL import Image

from detector import detect_vehicles

image_path = None

def upload_image():
    global image_path

    selected_path = filedialog.askopenfilename(
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png *.bmp *.webp")
        ]
    )
    if selected_path:

        image_path = selected_path
        total_label.configure(text="Total Vehicles: 0")
        car_label.configure(text="Cars: 0")
        motorcycle_label.configure(text="Motorcycles: 0")
        bus_label.configure(text="Buses: 0")
        truck_label.configure(text="Trucks: 0")

        image = Image.open(image_path)
        image.thumbnail((600, 450))

        preview_image = ctk.CTkImage(
            light_image=image,
            size=image.size
        )

        image_label.configure(
            image=preview_image,
            text=""
        )
        image_label.image = preview_image

    

def reset_image():
    global image_path

    image_path = None
    
    image_label.configure(
        image="",
        text="Upload an image to begin"
    )

    image_label.image = None
    total_label.configure(text="Total Vehicles: 0")
    car_label.configure(text="Cars: 0")
    motorcycle_label.configure(text="Motorcycles: 0")
    bus_label.configure(text="Buses: 0")
    truck_label.configure(text="Trucks: 0")

def run_detection():
    if not image_path :
        return

    vehicle_counts, annotated_image = detect_vehicles(image_path)

    image = Image.fromarray(annotated_image)
    image.thumbnail((600, 450))
    preview_image = ctk.CTkImage(
        light_image=image,
        size=image.size
    )
    image_label.configure(
        image=preview_image,
        text=""
    )
    image_label.image = preview_image

    car_label.configure(
        text=f"Cars: {vehicle_counts['car']}"
    )
    motorcycle_label.configure(
        text=f"Motorcycles: {vehicle_counts['motorcycle']}"
    )
    bus_label.configure(
        text=f"Buses: {vehicle_counts['bus']}"
    )
    truck_label.configure(
        text=f"Trucks: {vehicle_counts['truck']}"
    )

    total_vehicles = sum(vehicle_counts.values())
    total_label.configure(
        text=f"Total Vehicles: {total_vehicles}"
    )

ctk.set_appearance_mode("light")

app = ctk.CTk()

app.title("Traffic AI - Vehicle Detection System")
app.geometry("1000x750")

heading = ctk.CTkLabel(app, 
                       text="TRAFFIC AI",
                       font=("Arial", 28, "bold"))
heading.pack(pady=(20, 5))

subtitle = ctk.CTkLabel(app, 
                        text="Intelligent Vehicle Detection and Counting System",
                        font=("Arial", 14))
subtitle.pack(pady=(0, 20))

main_frame = ctk.CTkFrame(
    app,
    fg_color="white",
    corner_radius=10
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=10
)

image_frame = ctk.CTkFrame(
    main_frame,
    fg_color="#F2F2F2",
    corner_radius=10
)
image_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=15,
    pady=15
)

image_label = ctk.CTkLabel(
    image_frame,
    text="Upload an image to begin",
    font=("Arial", 18)
)
image_label.pack(expand=True)

control_frame = ctk.CTkFrame(
    main_frame,
    fg_color="#F7F7F7",
    corner_radius=10,
    width=280
)
control_frame.pack(
    side="right",
    fill="y",
    padx=15,
    pady=15
)
control_frame.pack_propagate(False)

control_heading = ctk.CTkLabel(
    control_frame,
    text="CONTROLS",
    font=("Arial", 20, "bold")
)
control_heading.pack(pady=(20, 15))

upload_button = ctk.CTkButton(
    control_frame,
    text="Upload Image",
    width=200,
    height=40,
    command=upload_image
)
upload_button.pack(pady=10)

detect_button = ctk.CTkButton(
    control_frame,
    text="Detect Vehicles",
    width=200,
    height=40,
    command=run_detection
)
detect_button.pack(pady=10)

reset_button = ctk.CTkButton(
    control_frame,
    text="Reset",
    width=200,
    height=40,
    command=reset_image
)
reset_button.pack(pady=10)

separator = ctk.CTkFrame(
    control_frame,
    height=3,
    fg_color="#BDBDBD"
)
separator.pack(
    fill="x",
    padx=20,
    pady=20
)

results_heading = ctk.CTkLabel(
    control_frame,
    text="DETECTION RESULTS",
    font=("Arial", 18, "bold")
)
results_heading.pack(pady=(5, 15))

total_label = ctk.CTkLabel(
    control_frame,
    text="Total Vehicles: 0",
    font=("Arial", 15),
    anchor="w"
)
total_label.pack(
    fill="x",
    padx=25,
    pady=10
)

car_label = ctk.CTkLabel(
    control_frame,
    text="Cars: 0",
    font=("Arial", 14),
    anchor="w"
)
car_label.pack(
    fill="x",
    padx=25,
    pady=5
)

motorcycle_label = ctk.CTkLabel(
    control_frame,
    text="Motorcycles: 0",
    font=("Arial", 14),
    anchor="w"
)
motorcycle_label.pack(
    fill="x",
    padx=25,
    pady=5
)

bus_label = ctk.CTkLabel(
    control_frame,
    text="Buses: 0",
    font=("Arial", 14),
    anchor="w"
)
bus_label.pack(
    fill="x",
    padx=25,
    pady=5
)

truck_label = ctk.CTkLabel(
    control_frame,
    text="Trucks: 0",
    font=("Arial", 14),
    anchor="w"
)
truck_label.pack(
    fill="x",
    padx=25,
    pady=5
)

app.mainloop()