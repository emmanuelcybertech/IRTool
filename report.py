from utils import count_severity, get_threat_summary


def generate_report(threats, output_file):
    severity_counts = count_severity(threats)
    threat_summary = get_threat_summary(threats)

    with open(output_file, "w") as file:
        file.write("IRTool - Incident Response Report\n")
        file.write("=" * 50 + "\n\n")

        file.write(f"Total threats detected: {len(threats)}\n\n")

        file.write("Severity Summary\n")
        file.write("-" * 50 + "\n")
        file.write(f"Critical: {severity_counts['CRITICAL']}\n")
        file.write(f"High: {severity_counts['HIGH']}\n")
        file.write(f"Medium: {severity_counts['MEDIUM']}\n")
        file.write(f"Low: {severity_counts['LOW']}\n\n")

        file.write("Threat Type Summary\n")
        file.write("-" * 50 + "\n")

        for threat_type, count in threat_summary.items():
            file.write(f"{threat_type}: {count}\n")

        file.write("\nDetailed Findings\n")
        file.write("=" * 50 + "\n\n")

        if not threats:
            file.write("No threats detected.\n")
            return

        for number, threat in enumerate(threats, start=1):
            recommendation = threat.get(
                "recommendation",
                "Investigate the source activity and review related security logs."
            )

            file.write(f"Threat #{number}\n")
            file.write("-" * 50 + "\n")
            file.write(f"Type: {threat['type']}\n")
            file.write(f"Severity: {threat['severity']}\n")
            file.write(f"Source: {threat['source']}\n")
            file.write(f"Timestamp: {threat['timestamp']}\n")
            file.write(f"Details: {threat['details']}\n")
            file.write(f"Recommendation: {recommendation}\n\n")
