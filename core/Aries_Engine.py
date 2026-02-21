from modules.network import NetworkModule
from modules.execution import ExecutionModule
from collectors.windows_defender import WindowsCollector
from scoring.dsi import calculate_score
from core.mitre_mapper import MitreMapper
from core.report_generator import ReportGenerator
class AriesEngine:

    def __init__(self):
        self.target_ip = None
        self.username = None
        self.password = None
         self.mitre = MitreMapper()
        self.attack_log = []
        self.execution_results = None
        self.log_results = None

    # -------------------------
    # Set Target & Credentials
    # -------------------------
    def set_target(self, ip):
        self.target_ip = ip
        print(f"[+] Target set to {ip}")

        self.username = input("Enter username: ")
        self.password = input("Enter password: ")

    # -------------------------
    # Run Execution Test
    # -------------------------
    def run_execution_test(self):
        self.mitre = MitreMapper()
    self.attack_log = []
    if not self.target_ip:
            print("[-] Set target first.")
            return

        module = ExecutionModule(
            self.target_ip,
            self.username,
            self.password
        )

        self.execution_results = module.run()

    # -------------------------
    # Collect Logs
    # -------------------------
    def collect_logs(self):
        if not self.target_ip:
            print("[-] Set target first.")
            return

        collector = WindowsCollector(
            self.target_ip,
            self.username,
            self.password
        )

        self.log_results = collector.run()

    # -------------------------
    # Generate Report
    # -------------------------
    def generate_report(self):

       reporter = ReportGenerator()

report = reporter.generate(
    self.target_ip,
    self.attack_log,
    self.detection_result,
    self.score
)

print("[+] Report generated: aries_report.json")
