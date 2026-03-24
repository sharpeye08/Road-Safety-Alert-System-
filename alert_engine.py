# defining alert rules

ALERT_RULES = {
    "PEDESTRAIN ON ROAD" : {
        "classes" : ["person"],
        "min_count" : 1,
        "message" : "Pedestrain detected on road!",
        "severity" : "HIGH",
    },
    "CONGESTION WARNING" : {
        "classes" : ["car" , "truck" , "bus" , "motorcycle"],
        "min_count" : 4,
        "message" : "Heavy vehicle congestion detected",
        "severity" : "MEDIUM",
    },
    "MOTORCYCLE DETECTED" : {
        "classes" : ["bus" , "truck"],
        "min_count" : 1,
        "message" : "Motorcycle on road - check for helmet",
        "severity" : "LOW",
    },
    "LARGE VEHICLE" : {
        "classes" : ["bus" , "truck"],
        "min_count" : 1,
        "message" : "Large vehicle (bus/truck) in frame",
        "severity" : "LOW",
    },
}

def run_alerts(detections :dict) -> list[dict]:
    triggered = []

    for alert_name, rule in ALERT_RULES.items():
        count = sum(detections.get(cls,0) for cls in rule["classes"])
        if count >= rule["min_count"]:
            triggered.append({
                "alert" : alert_name,
                "message" : rule["message"],
                "severity" : rule["severity"],
                "count" : count,
            })
    return triggered
