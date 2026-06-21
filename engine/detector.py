from datetime import datetime


FAILED_LOGIN_THRESHOLD = 5


def detect_attacks(correlated_events):
    """
    Detect attack patterns.
    """

    detections = []

    for ip, events in correlated_events.items():

        failed_logins = 0
        successful_login = False
        privilege_escalation = False

        for event in events:

            event_type = event.get("event")

            if event_type == "failed_login":
                failed_logins += 1

            elif event_type == "successful_login":
                successful_login = True

            elif event_type == "privilege_escalation":
                privilege_escalation = True

        # Brute Force Detection
        if failed_logins >= FAILED_LOGIN_THRESHOLD and successful_login:

            detections.append({
                "attack": "Brute Force Attack",
                "source_ip": ip,
                "severity": "HIGH",
                "failed_logins": failed_logins
            })

        # Privilege Escalation Detection
        if successful_login and privilege_escalation:

            detections.append({
                "attack": "Privilege Escalation",
                "source_ip": ip,
                "severity": "CRITICAL"
            })

    return detections