import json
import os
from datetime import datetime


REPORT_FILE = "reports/attack_timeline.json"


def generate_timeline(detections):
    """
    Save attack timeline.
    """

    timeline = []

    for attack in detections:

        timeline.append({
            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "attack": attack["attack"],
            "source_ip": attack["source_ip"],
            "severity": attack["severity"]
        })

    os.makedirs("reports", exist_ok=True)

    with open(REPORT_FILE, "w") as file:
        json.dump(timeline, file, indent=4)