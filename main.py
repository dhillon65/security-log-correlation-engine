"""
Security Log Correlation Engine
Main Entry Point
"""

from engine.parser import load_logs
from engine.correlator import correlate_events
from engine.detector import detect_attacks
from engine.timeline import generate_timeline


def main():
    print("=" * 50)
    print("SECURITY LOG CORRELATION ENGINE")
    print("=" * 50)

    logs = load_logs()

    if not logs:
        print("[!] No logs found.")
        return

    correlated_events = correlate_events(logs)

    detections = detect_attacks(correlated_events)

    generate_timeline(detections)

    print(f"\n[+] Total Events Loaded: {len(logs)}")
    print(f"[+] Attacks Detected: {len(detections)}")
    print("[+] Timeline saved to reports/attack_timeline.json")


if __name__ == "__main__":
    main()