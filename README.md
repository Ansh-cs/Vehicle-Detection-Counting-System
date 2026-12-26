
# Vehicle Detection and Counting System

## Overview

Vehicle Detection and Counting System is a Python-based desktop application that uses computer vision to detect and count vehicles in traffic images.

The application uses a pretrained YOLO11n model to identify vehicles and displays the detection results through a graphical user interface built with CustomTkinter.

## Features

- Upload traffic images.
- Preview uploaded images.
- Detect vehicles using YOLO11n.
- Count different categories of vehicles.
- Display annotated images with detection boxes.
- Reset the application to process another image.

## Vehicle Categories

The application currently counts:

- Cars
- Motorcycles
- Buses
- Trucks

## Technologies Used

- Python 3.12
- CustomTkinter
- Ultralytics YOLO11n
- OpenCV
- Pillow

## Project Structure

```text
Vehicle Detection and Counting System/
│
├── main.py
├── detector.py
├── requirements.txt
├── README.md
└── yolo11n.pt
```

## Model

This project uses the pretrained YOLO11n model (`yolo11n.pt`) from Ultralytics.

The model detects objects in uploaded images. The application counts the four vehicle categories listed above.

## Project Scope

This project currently supports image-based vehicle detection and counting. It does not include live CCTV monitoring, video processing, traffic signal control, or custom model training.

## Author

Developed by Ansh
