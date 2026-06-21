import json
import os


LOG_FILES = [
    "logs/firewall_logs.json",
    "logs/auth_logs.json",
    "logs/system_logs.json"
]


def load_logs():
    """
    Load logs from all configured sources.
    """

    all_logs = []

    for log_file in LOG_FILES:

        if not os.path.exists(log_file):
            print(f"[!] Missing file: {log_file}")
            continue

        try:
            with open(log_file, "r") as file:
                data = json.load(file)

                if isinstance(data, list):
                    all_logs.extend(data)
                else:
                    all_logs.append(data)

        except Exception as e:
            print(f"[ERROR] {log_file}: {e}")

    all_logs.sort(key=lambda x: x.get("timestamp", ""))

    return all_logs