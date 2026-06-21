from collections import defaultdict


def correlate_events(logs):
    """
    Group logs by source IP.
    """

    grouped_events = defaultdict(list)

    for event in logs:

        ip = event.get("source_ip", "unknown")

        grouped_events[ip].append(event)

    return grouped_events