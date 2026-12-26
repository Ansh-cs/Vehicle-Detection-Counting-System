from ultralytics import YOLO
import cv2

model = YOLO("yolo11n.pt")

def detect_vehicles(image_path):

    results = model(image_path)
    annotated_image = results[0].plot()
    annotated_image = cv2.cvtColor(
        annotated_image,
        cv2.COLOR_BGR2RGB
    )
    boxes = results[0].boxes
    classes = boxes.cls
    names = results[0].names

    vehicle_counts = {
        "car": 0,
        "motorcycle": 0,
        "bus": 0,
        "truck": 0
    }

    for class_id in classes:
        class_id = int(class_id)
        vehicle_name = names[class_id]
        if vehicle_name in vehicle_counts:
            vehicle_counts[vehicle_name] += 1

    return vehicle_counts, annotated_image

