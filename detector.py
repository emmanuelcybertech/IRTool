def detect_threats(entries):
    threats = []

    for entry in entries:
        event = entry["event"]

        if event == "LOGIN_FAILED":
            threats.append({
                "type": "Brute Force Attempt",
                "severity": "HIGH",
                "source": entry["source"],
                "details": entry["details"],
                "timestamp": entry["timestamp"],
                "recommendation": (
                    "Review authentication logs and investigate "
                    "repeated login failures."
                )
            })

        elif event == "PORT_SCAN":
            threats.append({
                "type": "Port Scanning",
                "severity": "MEDIUM",
                "source": entry["source"],
                "details": entry["details"],
                "timestamp": entry["timestamp"],
                "recommendation": (
                    "Investigate the source IP and review network "
                    "activity for further reconnaissance."
                )
            })

        elif event == "PRIVILEGE_ESCALATION":
            threats.append({
                "type": "Privilege Escalation",
                "severity": "CRITICAL",
                "source": entry["source"],
                "details": entry["details"],
                "timestamp": entry["timestamp"],
                "recommendation": (
                    "Immediately investigate the account and review "
                    "privileged activity."
                )
            })

    return threats
