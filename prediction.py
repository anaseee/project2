from ultralytics import YOLO
model=YOLO(r"C:\Users\Asus1\OneDrive\Desktop\dl\runs\detect\train-3\weights\best.pt")
import cv2
c=cv2.VideoCapture(0)
while True:
    r,f=c.read()
    d=model(f)
    dd=d[0].plot()
    cv2.imshow('aaa',dd)
    # cv2.imwrite("abc.jpg",f)
    cv2.waitKey(1)

