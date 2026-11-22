"""Small, known-packet tests for our offline PCAP transformations."""

import json
import tempfile
import unittest
from pathlib import Path

from scapy.all import Ether, IP, TCP, UDP, Raw, rdpcap, wrpcap

from our_work.scripts.pcap_modifier import (
    append_payload_bytes,
    delay_interpacket_gaps,
    duplicate_every_nth_packet,
    main,
    remove_every_nth_packet,
    set_tcp_flags,
)


def sample_packets():
    packets = [
        Ether() / IP(src="192.0.2.1", dst="192.0.2.2") /
        TCP(sport=12000, dport=1883, seq=1, flags="PA") / Raw(load=b"one"),
        Ether() / IP(src="192.0.2.1", dst="192.0.2.2") /
        UDP(sport=12001, dport=5683) / Raw(load=b"two"),
        Ether() / IP(src="192.0.2.1", dst="192.0.2.2") /
        TCP(sport=12000, dport=1883, seq=4, flags="A") / Raw(load=b"three"),
    ]
    for index, packet in enumerate(packets):
        packet.time = 10.0 + index * 0.1
    return packets


class PcapModifierTests(unittest.TestCase):
    def test_delay_adds_to_each_interpacket_gap_and_preserves_source(self):
        source = sample_packets()
        changed, selected, skipped = delay_interpacket_gaps(source, 200)
        self.assertEqual(selected, [2, 3])
        self.assertEqual(skipped, [])
        self.assertAlmostEqual(float(changed[1].time) - float(changed[0].time), 0.3)
        self.assertAlmostEqual(float(changed[2].time) - float(changed[1].time), 0.3)
        self.assertAlmostEqual(float(source[1].time) - float(source[0].time), 0.1)

    def test_length_appends_bytes_and_leaves_source_unchanged(self):
        source = sample_packets()
        before = len(bytes(source[0]))
        changed, selected, skipped = append_payload_bytes(source, bytes.fromhex("aabb"))
        self.assertEqual(selected, [1, 2, 3])
        self.assertEqual(skipped, [])
        self.assertEqual(bytes(changed[0][Raw].load), b"one\xaa\xbb")
        self.assertEqual(len(bytes(changed[0])), before + 2)
        self.assertEqual(bytes(source[0][Raw].load), b"one")
        reparsed = Ether(bytes(changed[0]))
        self.assertEqual(reparsed[IP].len, len(bytes(reparsed[IP])))
        self.assertIsNotNone(reparsed[TCP].chksum)

    def test_payload_append_updates_pcap_wire_length(self):
        with tempfile.TemporaryDirectory() as temporary:
            source_path = Path(temporary) / "source.pcap"
            target_path = Path(temporary) / "padded.pcap"
            wrpcap(str(source_path), sample_packets())
            source = rdpcap(str(source_path))
            changed, _, _ = append_payload_bytes(source, b"\x00")
            wrpcap(str(target_path), changed)
            self.assertEqual(
                [packet.wirelen for packet in rdpcap(str(target_path))],
                [packet.wirelen + 1 for packet in source],
            )

    def test_remove_every_nth_packet(self):
        changed, removed, skipped = remove_every_nth_packet(sample_packets(), 2)
        self.assertEqual(removed, [2])
        self.assertEqual(skipped, [])
        self.assertEqual(len(changed), 2)
        self.assertEqual(bytes(changed[1][Raw].load), b"three")

    def test_duplicate_every_nth_packet(self):
        changed, duplicated, skipped = duplicate_every_nth_packet(sample_packets(), 2)
        self.assertEqual(duplicated, [2])
        self.assertEqual(skipped, [])
        self.assertEqual(len(changed), 4)
        self.assertEqual(bytes(changed[1]), bytes(changed[2]))

    def test_tcp_flags_change_only_tcp_packets(self):
        changed, selected, skipped = set_tcp_flags(sample_packets(), "R")
        self.assertEqual(selected, [1, 3])
        self.assertEqual(skipped, [2])
        self.assertEqual(str(changed[0][TCP].flags), "R")
        self.assertEqual(str(changed[2][TCP].flags), "R")
        self.assertTrue(changed[1].haslayer(UDP))

    def test_combined_all_tracks_original_packets_after_drop_and_duplicate(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source_path = base / "tiny.pcap"
            output_dir = base / "out"
            wrpcap(str(source_path), sample_packets())
            source_before = source_path.read_bytes()
            original = rdpcap(str(source_path))
            main([
                "--input", str(source_path), "--test", "combined-all",
                "--output-dir", str(output_dir), "--every", "2",
                "--delay-ms", "200", "--append-hex", "aabb", "--tcp-flags", "R",
            ])
            manifest = json.loads((output_dir / "tiny.combined-all.manifest.json").read_text())
            self.assertEqual(manifest["parameters"]["source_packet_indices_1_based"], [1, 3, 3])
            modified = rdpcap(str(output_dir / "tiny.combined-all.pcap"))
            self.assertEqual(len(modified), 3)
            for packet, source_id in zip(modified, [1, 3, 3]):
                source = original[source_id - 1]
                self.assertEqual(packet.wirelen, source.wirelen + 2)
                self.assertEqual(packet[Raw].load, source[Raw].load + b"\xaa\xbb")
                self.assertEqual(str(packet[TCP].flags), "R")
                self.assertAlmostEqual(float(packet.time), float(source.time) + (source_id - 1) * 0.2)
            self.assertEqual(bytes(modified[1]), bytes(modified[2]))
            self.assertEqual(modified[1].time, modified[2].time)
            self.assertEqual(source_path.read_bytes(), source_before)

    def test_all_writes_five_independent_outputs_and_manifests(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source_path = base / "tiny.pcap"
            output_dir = base / "out"
            wrpcap(str(source_path), sample_packets())
            source_before = source_path.read_bytes()

            result = main([
                "--input", str(source_path), "--test", "all",
                "--output-dir", str(output_dir), "--every", "2",
                "--delay-ms", "200", "--append-hex", "aabb", "--tcp-flags", "R",
            ])

            self.assertEqual(result, 0)
            names = {"delay", "length", "drop", "duplicate", "tcp-flags"}
            for name in names:
                output = output_dir / f"tiny.{name}.pcap"
                manifest_path = output_dir / f"tiny.{name}.manifest.json"
                self.assertTrue(output.is_file())
                self.assertTrue(manifest_path.is_file())
                manifest = json.loads(manifest_path.read_text())
                self.assertEqual(manifest["disturbance"], name)
                self.assertEqual(manifest["packet_count_before"], 3)
                self.assertEqual(len(rdpcap(str(output))), manifest["packet_count_after"])
            self.assertEqual(source_path.read_bytes(), source_before)


if __name__ == "__main__":
    unittest.main()
