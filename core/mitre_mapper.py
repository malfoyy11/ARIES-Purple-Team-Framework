class MitreMapper:

    TECHNIQUES = {
        "network_scan": {
            "id": "T1595",
            "name": "Active Scanning",
            "tactic": "Reconnaissance"
        },
        "winrm_execution": {
            "id": "T1021",
            "name": "Remote Services",
            "tactic": "Lateral Movement"
        },
        "powershell_execution": {
            "id": "T1059.001",
            "name": "PowerShell",
            "tactic": "Execution"
        }
    }

    def get_technique(self, action):
        return self.TECHNIQUES.get(action, None)