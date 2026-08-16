from parser import parse_log
from detector import detect_threats
from report import generate_report


def main():
    log_file = "logs/incident.log"
    report_file = "reports/incident_report.txt"

    entries = parse_log(log_file)
    threats = detect_threats(entries)

    print("=== IRTool Incident Analysis ===")
    print(f"Log entries analyzed: {len(entries)}")
    print(f"Threats detected: {len(threats)}")
    print()

    for threat in threats:
        print(f"[{threat['severity']}] {threat['type']}")
        print(f"Source: {threat['source']}")
        print(f"Time: {threat['timestamp']}")
        print(f"Details: {threat['details']}")
        print("-" * 50)

    generate_report(threats, report_file)

    print(f"\nReport saved to: {report_file}")


if __name__ == "__main__":
    main()
