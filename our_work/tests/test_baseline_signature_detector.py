"""Checks the reference-signature prototype on known controlled changes."""

import unittest

from scapy.all import Ether, IP, Raw, TCP, UDP

from our_work.scripts.baseline_signature_detector import detect_deviations
from our_work.scripts.pcap_modifier import (
    append_payload_bytes,
    delay_interpacket_gaps,
    duplicate_every_nth_packet,
    remove_every_nth_packet,
    set_tcp_flags,
)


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


class BaselineSignatureDetectorTests(unittest.TestCase):
    def test_clean_reference_has_no_alert(self):
        source = sample_packets()
        result = detect_deviations(source, source)
        self.assertFalse(result["flagged"])
        self.assertEqual(result["alerts"], [])

    def test_detects_all_five_controlled_changes(self):
        source = sample_packets()
        cases = {
            "delay": delay_interpacket_gaps(source, 200)[0],
            "length": append_payload_bytes(source, b"\x00")[0],
            "drop": remove_every_nth_packet(source, 2)[0],
            "duplicate": duplicate_every_nth_packet(source, 2)[0],
            "tcp-flags": set_tcp_flags(source, "R")[0],
        }
        expected = {
            "delay": "inter_packet_timing_changed",
            "length": "packet_length_pattern_changed",
            "drop": "packets_removed_or_missing",
            "duplicate": "packets_duplicated_or_replayed",
            "tcp-flags": "tcp_flag_pattern_changed",
        }
        for name, packets in cases.items():
            with self.subTest(disturbance=name):
                result = detect_deviations(source, packets, timing_tolerance_ms=10)
                self.assertTrue(result["flagged"])
                self.assertIn(expected[name], result["alerts"])


if __name__ == "__main__":
    unittest.main()
