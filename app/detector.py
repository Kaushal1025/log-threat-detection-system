def detect_threats(parsed_logs):
    threats = []

    for log in parsed_logs:
        if "failed login" in log.lower():
            threats.append({
                "type": "Brute Force Attempt",
                "severity": "High",
                "log": log.strip()
            })

        elif "sql injection" in log.lower():
            threats.append({
                "type": "SQL Injection Attempt",
                "severity": "Critical",
                "log": log.strip()
            })

        elif "unauthorized access" in log.lower():
            threats.append({
                "type": "Unauthorized Access",
                "severity": "Medium",
                "log": log.strip()
            })

    return threats