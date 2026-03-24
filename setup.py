import requests
from ultralytics import YOLO

# downloading a test traffic image
url = "https://ultralytics.com/images/bus.jpg"
with open("traffic.jpg" , "wb") as f:
    f.write(requests.get(url).content)

print("Traffic Image Saved")

model = YOLO("yolov8n.pt")
results = model("traffic.jpg" , verbose = False)

print(f"{"Label" : <15} {"Confidence" : >10} {"Bounding Box"}")
print("-" * 55)

for box in results[0].boxes:
    label = model.names[int(box.cls)]
    conf = float(box.conf)
    x1, y1, x2, y2 = [int(v) for v in box.xyxy[0].tolist()]
    print(f"{label: <15} {conf: >9.1%} [{x1}, {y1}, {x2}, {y2}]")

    
