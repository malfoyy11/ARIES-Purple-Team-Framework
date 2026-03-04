class DetectionClassifier:

    def classify_detection(self, logs_found, blocked=False):
        if blocked:
            return "PREVENTED"
        elif logs_found:
            return "DETECTED"
        else:
            return "NOT_DETECTED"