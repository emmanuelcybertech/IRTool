def count_severity(threats):
    counts = {
        "LOW": 0,
        "MEDIUM": 0,
        "HIGH": 0,
        "CRITICAL": 0
    }

    for threat in threats:
        severity = threat["severity"]

        if severity in counts:
            counts[severity] += 1

    return counts


def get_threat_summary(threats):
    summary = {}

    for threat in threats:
        threat_type = threat["type"]

        if threat_type not in summary:
            summary[threat_type] = 0

        summary[threat_type] += 1

    return summary
