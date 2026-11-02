#!/usr/bin/env python3
"""Check whether each generated PCAP contains its intended offline change.

This is a paired-capture integrity check, not the IoT-AD anomaly detector.
It compares each output with the clean source capture.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from scapy.all import TCP, rdpcap


def packet_bytes(packet):
    return bytes(packet)


def verify_delay(source, changed, delay_ms):
    if len(source) != len(changed):
        return False, f"packet count differs: {len(source)} vs {len(changed)}"
    expected_step = delay_ms / 1000.0
    errors = [
        abs((float(after.time) - float(before.time)) - index * expected_step)
        for index, (before, after) in enumerate(zip(source, changed))
    ]
    max_error = max(errors, default=0.0)
    passed = max_error < 1e-5 and (len(source) <= 1 or errors[-1] < 1e-5)
    return passed, f"packets={len(source)}, added={delay_ms:g} ms per gap, max timestamp error={max_error:.8f}s"


def verify_length(source, changed):
    if len(source) != len(changed):
        return False, f"packet count differs: {len(source)} vs {len(changed)}"
    deltas = [len(packet_bytes(b)) - len(packet_bytes(a)) for a, b in zip(source, changed)]
    changed_count = sum(delta != 0 for delta in deltas)
    passed = changed_count > 0 and all(delta in (0, 1) for delta in deltas)
    return passed, f"packets={len(source)}, packets lengthened by 1 byte={sum(d == 1 for d in deltas)}, unchanged={sum(d == 0 for d in deltas)}"


def verify_drop(source, changed, every):
    expected = [packet_bytes(packet) for index, packet in enumerate(source, start=1) if index % every]
    actual = [packet_bytes(packet) for packet in changed]
    removed = len(source) - len(changed)
    passed = actual == expected and removed > 0
    return passed, f"packets={len(source)} -> {len(changed)}, removed={removed}, expected every {every}th packet"


def verify_duplicate(source, changed, every):
    expected = []
    duplicate_count = 0
    for index, packet in enumerate(source, start=1):
        raw = packet_bytes(packet)
        expected.append(raw)
        if index % every == 0:
            expected.append(raw)
            duplicate_count += 1
    actual = [packet_bytes(packet) for packet in changed]
    passed = actual == expected and duplicate_count > 0
    return passed, f"packets={len(source)} -> {len(changed)}, expected duplicate insertions={duplicate_count}"


def verify_tcp_flags(source, changed, flags):
    if len(source) != len(changed):
        return False, f"packet count differs: {len(source)} vs {len(changed)}"
    tcp_indices = [i for i, packet in enumerate(source) if packet.haslayer(TCP)]
    changed_flags = sum(
        str(before[TCP].flags) != flags for before in source if before.haslayer(TCP)
    )
    non_tcp_unchanged = all(
        packet_bytes(before) == packet_bytes(after)
        for before, after in zip(source, changed)
        if not before.haslayer(TCP)
    )
    flags_ok = all(str(changed[i][TCP].flags) == flags for i in tcp_indices)
    passed = bool(tcp_indices) and changed_flags > 0 and flags_ok and non_tcp_unchanged
    return passed, f"packets={len(source)}, TCP packets checked={len(tcp_indices)}, flags changed={changed_flags}, target flags={flags}, non-TCP unchanged={non_tcp_unchanged}"


def verify_all(source_path: Path, output_dir: Path, delay_ms: float, every: int, flags: str):
    source = rdpcap(str(source_path))
    checks = {
        "delay": verify_delay,
        "length": verify_length,
        "drop": lambda a, b: verify_drop(a, b, every),
        "duplicate": lambda a, b: verify_duplicate(a, b, every),
        "tcp-flags": lambda a, b: verify_tcp_flags(a, b, flags),
    }
    results = {}
    for name, check in checks.items():
        path = output_dir / f"{source_path.stem}.{name}.pcap"
        if not path.is_file():
            results[name] = {"passed": False, "detail": f"missing output: {path}"}
            continue
        modified = rdpcap(str(path))
        passed, detail = (check(source, modified, delay_ms) if name == "delay" else check(source, modified))
        results[name] = {"passed": passed, "detail": detail, "output": str(path)}
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="original source PCAP")
    parser.add_argument("--output-dir", type=Path, required=True, help="directory containing the five generated PCAPs")
    parser.add_argument("--delay-ms", type=float, default=100.0)
    parser.add_argument("--every", type=int, default=10)
    parser.add_argument("--tcp-flags", default="R")
    parser.add_argument("--report", type=Path, help="optional JSON report path")
    args = parser.parse_args(argv)
    if args.delay_ms <= 0 or args.every < 2:
        parser.error("delay-ms must be positive and every must be at least 2")
    if not args.source.is_file():
        parser.error(f"source capture not found: {args.source}")
    results = verify_all(args.source, args.output_dir, args.delay_ms, args.every, args.tcp_flags.upper())
    for name, result in results.items():
        print(f"{'PASS' if result['passed'] else 'FAIL'} {name}: {result['detail']}")
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps({
            "source": str(args.source),
            "scope": "paired-PCAP disturbance verification only; not IoT-AD anomaly detection",
            "results": results,
        }, indent=2) + "\n", encoding="utf-8")
        print(f"report saved: {args.report}")
    return 0 if all(result["passed"] for result in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
