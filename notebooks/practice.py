from ultralytics import YOLO
import matplotlib.pyplot as plt 

model = YOLO("yolov8n.pt")  

results = model("data/samples/chicken1.jpg")

r = results[0]
det_boxes = r.plot()
plt.imshow(det_boxes)
plt.axis("off")
plt.show()