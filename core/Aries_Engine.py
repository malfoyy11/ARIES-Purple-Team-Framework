from modules.network import NetworkModule
from modules.execution import ExecutionModule
from collectors.windows_defender import WindowsCollector
from scoring.detection_classifier import DetectionClassifier
from scoring.dsi import calculate_score
from core.mitre_mapper import MitreMapper
from core.report_generator import ReportGenerator


class AriesEngine:

    def __init__(self):
        self.target_ip = None
        self.username = None
        self.password = None
        self.classifier = DetectionClassifier()
        self.mitre = MitreMapper()
        self.attack_log = []
        self.execution_results = None
        self.log_results = None
        self.detection_result = None
        self.score = 0

    # -------------------------
    # Set Target
    # -------------------------
    def set_target(self, ip):
        self.target_ip = ip
        print(f"[+] Target set to {ip}")

        self.username = input("Enter username: ")
        self.password = input("Enter password: ")

    # -------------------------
    # Network Test
    # -------------------------
    def run_network_test(self):
        if not self.target_ip:
            print("[-] Set target first.")
            return

        module = NetworkModule(self.target_ip)
        result = module.run()

        self.attack_log.append({
            "technique": "T1595",
            "tactic": "Reconnaissance",
            "result": result
        })

        print("[+] Network simulation completed.")

    # -------------------------
    # Execution Test
    # -------------------------
    def run_execution_test(self):
        if not self.target_ip:
            print("[-] Set target first.")
            return

        module = ExecutionModule(
            self.target_ip,
            self.username,
            self.password
        )

        self.execution_results = module.run()

        self.attack_log.append({
            "technique": "T1021",
            "tactic": "Lateral Movement",
            "result": self.execution_results
        })

        print("[+] Execution simulation completed.")

    # -------------------------
    # Collect Logs
    # -------------------------
   def collect_logs(self):
   self.detection_result = self.classifier.classify_detection(
    logs_found=self.log_results
)
    collector = WindowsCollector(
        self.target_ip,
        self.username,
        self.password
    )

    self.log_results = collector.run()

    self.detection_result = classify_detection(self.log_results)

    print(f"[+] Detection classified as: {self.detection_result}")
        )

        self.log_results = collector.run()

        self.detection_result = self.classifier.classify_(
    logs_found=self.log_results
)

        print(f"[+] Detection classified as: {self.detection_result}")

    # -------------------------
    # Generate Report
    # -------------------------
    def generate_report(self):
        if not self.detection_result:
            print("[-] Run collect first.")
            return

        self.score = calculate_score(self.detection_result)

        reporter = ReportGenerator()

        reporter.generate(
            target=self.target_ip,
            attacks=self.attack_log,
            detection=self.detection_result,
            score=self.score
        )

        print("[+] Report generated: aries_report.json")