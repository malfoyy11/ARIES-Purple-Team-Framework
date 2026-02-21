import json
from datetime import datetime

class ReportGenerator:

    def generate(self, target, techniques, classification, score):
        report = {
            "framework": "ARIES",
            "timestamp": str(datetime.now()),
            "target": target,
            "techniques_executed": techniques,
            "detection_classification": classification,
            "defensive_strength_index": score
        }

        with open("aries_report.json", "w") as f:
            json.dump(report, f, indent=4)

        return report