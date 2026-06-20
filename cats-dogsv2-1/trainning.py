from ultralytics import YOLO
model=YOLO("yolov8n.pt")
model.train(data="C:\\Users\\Asus1\\OneDrive\\Desktop\\dl\\cats-dogsv2-1\\data.yaml", epochs=100, imgsz=640)