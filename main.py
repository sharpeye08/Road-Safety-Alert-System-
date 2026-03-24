from ultralytics import YOLO
from collections import Counter
from alert_engine import run_alerts
import cv2

SEVERITY_COLORS = {
    "HIGH":   "\033[91m",   # red
    "MEDIUM": "\033[93m",   # yellow
    "LOW":    "\033[94m",   # blue
}
RESET = "\033[0m"

def analyze_image(image_path : str):
    model = YOLO("yolov8n.pt")
    results = model(image_path, verbose = False)

    # counting detections per class
    detections = Counter()
    for box in results[0].boxes:
        label = model.names[int(box.cls)]
        detections[label] +=1
        
    # print what was detected
    print("Detectionsm :")
    for label, count in detections.items():
        print(f"{label} : {count}")

    # run alert rules
    alerts = run_alerts(dict(detections))

    print("Alerts :")
    if not alerts:
        print("No alerts, scene looks safe")
    else :
        for a in alerts:
            color = SEVERITY_COLORS[a["severity"]]
            print(f"   {color}[{a['severity']}] {a['alert']}{RESET}")
            print(f"          → {a['message']} (count: {a['count']})")

    # save annotated image
    # REPLACE with this:
    results[0].save(filename="output.jpg")
    out_path = "output.jgp"
    print(f"Annotated Image save -> {out_path}")

if __name__ == "__main__":
    analyze_image("traffic.jpg")
