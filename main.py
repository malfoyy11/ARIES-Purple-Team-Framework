from modules.execution import ExecutionModule
from scoring.detection_classifier import DetectionClassifier


class AriesEngine:

    def __init__(self):
        self.target_ip = None
        self.execution_module = ExecutionModule()
        self.classifier = DetectionClassifier()
        self.logs_found = False
        self.blocked = False

    def set_target(self, ip):
        self.target_ip = ip

    def run_network_test(self):
        print("[*] Running network simulation...")
        # Example logic
        self.logs_found = True

    def run_execution_test(self):
        print("[*] Running execution simulation...")
        result = self.execution_module.execute(self.target_ip)

        # Example result simulation
        self.logs_found = True
        self.blocked = False

    def collect_logs(self):
        print("[*] Collecting logs...")
        # Simulate detection state

    def generate_report(self):
        status = self.classifier.classify_(
            self.logs_found,
            self.blocked
        )

        print("\n=== DEFENSIVE REPORT ===")
        print(f"Target: {self.target_ip}")
        print(f"Detection Status: {status}")
        print("========================\n")