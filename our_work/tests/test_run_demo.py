"""Integration test for the one-command five-disturbance demonstration."""

import json
import tempfile
import unittest
from pathlib import Path

from scapy.all import Ether, IP, Raw, TCP, UDP, wrpcap

from our_work.scripts.run_demo import main


def sample_packets():
    packets = [
        Ether() / IP(src="192.0.2.1", dst="192.0.2.2") /
        TCP(sport=12000, dport=1883, seq=1, flags="PA") / Raw(load=b"one"),
        Ether() / IP(src="192.0.2.2", dst="192.0.2.1") /
        UDP(sport=5683, dport=12001) / Raw(load=b"two"),
        Ether() / IP(src="192.0.2.1", dst="192.0.2.2") /
        TCP(sport=12000, dport=1883, seq=4, flags="A") / Raw(load=b"three"),
    ]
    for index, packet in enumerate(packets):
        packet.time = 10.0 + index * 0.1
    return packets


class RunDemoTests(unittest.TestCase):
    def test_one_command_generates_and_flags_all_five_variants(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "clean.pcap"
            output = root / "variants"
            report = root / "results.json"
            wrpcap(str(source), sample_packets())

            result = main([
                "--reference", str(source),
                "--output-dir", str(output),
                "--report", str(report),
                "--delay-ms", "200",
                "--every", "2",
                "--append-hex", "aabb",
                "--tcp-flags", "R",
            ])

            self.assertEqual(result, 0)
            saved = json.loads(report.read_text(encoding="utf-8"))
            self.assertTrue(saved["summary"]["clean_reference_matched"])
            self.assertEqual(saved["summary"]["disturbances_flagged"], 5)
            self.assertTrue(saved["summary"]["all_expected_behavior_observed"])


if __name__ == "__main__":
    unittest.main()
