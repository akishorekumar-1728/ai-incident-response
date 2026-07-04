import json
import os
from datetime import datetime

from database.db import save_db


def save_incident(data, analysis):

    os.makedirs("reports", exist_ok=True)

    severity = "Medium"

    text = analysis.lower()

    if "critical" in text or "high" in text:
        severity = "High"

    elif "low" in text:
        severity = "Low"

    save_db(
        data["pod"],
        data["status"],
        severity,
        analysis
    )

    filename = f"reports/{data['pod']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    report = {
        "pod": data["pod"],
        "status": data["status"],
        "severity": severity,
        "analysis": analysis
    }

    with open(filename, "w") as f:
        json.dump(report, f, indent=4)

    print(f"Saved report: {filename}")