import unittest

from engine.correlator import correlate_events
from engine.detector import detect_attacks


class TestSecurityEngine(unittest.TestCase):

    def test_brute_force_detection(self):

        sample_logs = [
            {"source_ip": "10.0.0.1", "event": "failed_login"},
            {"source_ip": "10.0.0.1", "event": "failed_login"},
            {"source_ip": "10.0.0.1", "event": "failed_login"},
            {"source_ip": "10.0.0.1", "event": "failed_login"},
            {"source_ip": "10.0.0.1", "event": "failed_login"},
            {"source_ip": "10.0.0.1", "event": "successful_login"}
        ]

        correlated = correlate_events(sample_logs)

        detections = detect_attacks(correlated)

        self.assertEqual(len(detections), 1)

        self.assertEqual(
            detections[0]["attack"],
            "Brute Force Attack"
        )

    def test_privilege_escalation_detection(self):

        sample_logs = [
            {"source_ip": "10.0.0.2", "event": "successful_login"},
            {"source_ip": "10.0.0.2", "event": "privilege_escalation"}
        ]

        correlated = correlate_events(sample_logs)

        detections = detect_attacks(correlated)

        self.assertEqual(len(detections), 1)

        self.assertEqual(
            detections[0]["attack"],
            "Privilege Escalation"
        )


if __name__ == "__main__":
    unittest.main()