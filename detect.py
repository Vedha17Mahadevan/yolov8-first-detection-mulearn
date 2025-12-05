from ultralytics import YOLO

# Load a pre-trained YOLOv8n model
model = YOLO("yolov8n.pt")

# Run detection on an online image
results = model("https://ultralytics.com/images/bus.jpg")

# Save the output image
results[0].save(filename="results.jpg")

print("Detection complete! Output saved as results.jpg")
