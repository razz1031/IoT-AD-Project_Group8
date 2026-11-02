#!/usr/bin/env python3
"""Compare PCAPs with a clean reference signature and report deviations.

This small offline prototype is inspired by IoT-AD packet-event signatures.
It is not the authors' complete detector and does not decide whether a change
is malicious. The caller must provide the clean reference PCAP.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from scapy.all import Ether, IP, IPv6, TCP, rdpcap


def _raw_packets(packets):
    return [bytes(packet) for packet in packets]


def _is_subsequence(shorter, longer):
    """Return whether every item in shorter appears in longer, in order."""
    cursor = 0
    for item in longer:
        if cursor < len(shorter) and shorter[cursor] == item:
            cursor += 1
    return cursor == len(shorter)


def _endpoint(packet, source):
    layer = IP if packet.haslayer(IP) else IPv6 if packet.haslayer(IPv6) else Ether
    if packet.haslayer(layer):
        return packet[layer].src if source else packet[layer].dst
    return None


def _directions(packets, reference_source):
    directions = []
    for packet in packets:
        source = _endpoint(packet, True)
        destination = _endpoint(packet, False)
        if source == reference_source:
            directions.append("outbound")
        elif destination == reference_source:
            directions.append("inbound")
        else:
            directions.append("other")
    return directions


def detect_deviations(reference_packets, observed_packets, timing_tolerance_ms=10.0):
    """Compare one observed trace against a single clean reference trace."""
    if not reference_packets:
        raise ValueError("reference capture contains no packets")
    if not observed_packets:
        raise ValueError("observed capture contains no packets")
    if timing_tolerance_ms < 0:
        raise ValueError("timing tolerance cannot be negative")

    reference_raw = _raw_packets(reference_packets)
    observed_raw = _raw_packets(observed_packets)
    reference_count = len(reference_packets)
    observed_count = len(observed_packets)
    count_delta = observed_count - reference_count
    alerts = []
    details = {}

    if count_delta < 0:
        missing = reference_count - observed_count
        details["packet_count"] = {
            "reference": reference_count,
            "observed": observed_count,
            "delta": count_delta,
        }
        if _is_subsequence(observed_raw, reference_raw):
            alerts.append("packets_removed_or_missing")
            details["removed_packet_count"] = missing
    elif count_delta > 0:
        extra = observed_count - reference_count
        details["packet_count"] = {
            "reference": reference_count,
            "observed": observed_count,
            "delta": count_delta,
        }
        if _is_subsequence(reference_raw, observed_raw):
            alerts.append("packets_duplicated_or_replayed")
            details["extra_packet_count"] = extra
    else:
        details["packet_count"] = {
            "reference": reference_count,
            "observed": observed_count,
            "delta": 0,
        }
        reference_lengths = [len(packet) for packet in reference_packets]
        observed_lengths = [len(packet) for packet in observed_packets]
        length_changes = [
            (index + 1, before, after)
            for index, (before, after) in enumerate(zip(reference_lengths, observed_lengths))
            if before != after
        ]
        if length_changes:
            alerts.append("packet_length_pattern_changed")
            details["packet_length_changes"] = {
                "count": len(length_changes),
                "examples_one_based": length_changes[:10],
            }

        reference_flags = [
            str(packet[TCP].flags) if packet.haslayer(TCP) else None
            for packet in reference_packets
        ]
        observed_flags = [
            str(packet[TCP].flags) if packet.haslayer(TCP) else None
            for packet in observed_packets
        ]
        flag_changes = [
            index + 1
            for index, (before, after) in enumerate(zip(reference_flags, observed_flags))
            if before != after
        ]
        if flag_changes:
            alerts.append("tcp_flag_pattern_changed")
            details["tcp_flag_changes"] = {
                "count": len(flag_changes),
                "examples_one_based": flag_changes[:10],
            }

        reference_source = next(
            (_endpoint(packet, True) for packet in reference_packets if _endpoint(packet, True)),
            None,
        )
        ref_directions = _directions(reference_packets, reference_source)
        obs_directions = _directions(observed_packets, reference_source)
        direction_changes = [
            index + 1
            for index, (before, after) in enumerate(zip(ref_directions, obs_directions))
            if before != after
        ]
        if direction_changes:
            alerts.append("packet_direction_pattern_changed")
            details["direction_changes"] = {
                "count": len(direction_changes),
                "examples_one_based": direction_changes[:10],
            }

        if reference_raw == observed_raw and reference_count > 1:
            reference_times = [float(packet.time) for packet in reference_packets]
            observed_times = [float(packet.time) for packet in observed_packets]
            reference_gaps = [b - a for a, b in zip(reference_times, reference_times[1:])]
            observed_gaps = [b - a for a, b in zip(observed_times, observed_times[1:])]
            gap_delta_ms = [
                (after - before) * 1000.0
                for before, after in zip(reference_gaps, observed_gaps)
            ]
            max_gap_delta_ms = max((abs(value) for value in gap_delta_ms), default=0.0)
            reference_duration = reference_times[-1] - reference_times[0]
            observed_duration = observed_times[-1] - observed_times[0]
            event_duration_delta_ms = (observed_duration - reference_duration) * 1000.0
            details["timing"] = {
                "changed_gap_count": sum(
                    abs(value) > timing_tolerance_ms for value in gap_delta_ms
                ),
                "gap_count": len(gap_delta_ms),
                "maximum_gap_change_ms": round(max_gap_delta_ms, 6),
                "event_duration_change_ms": round(event_duration_delta_ms, 6),
                "tolerance_ms": timing_tolerance_ms,
            }
            if max_gap_delta_ms > timing_tolerance_ms:
                alerts.append("inter_packet_timing_changed")

    return {
        "flagged": bool(alerts),
        "alerts": alerts,
        "details": details,
        "scope": (
            "single-reference offline signature comparison; not a maliciousness "
            "verdict or full IoT-AD reproduction"
        ),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, required=True, help="clean reference PCAP")
    parser.add_argument(
        "--input",
        type=Path,
        action="append",
        required=True,
        help="PCAP to compare; repeat for multiple inputs",
    )
    parser.add_argument("--timing-tolerance-ms", type=float, default=10.0)
    parser.add_argument("--json", type=Path, help="optional JSON results file")
    args = parser.parse_args(argv)
    if not args.reference.is_file():
        parser.error(f"reference PCAP not found: {args.reference}")
    missing_inputs = [path for path in args.input if not path.is_file()]
    if missing_inputs:
        parser.error("input PCAP not found: " + ", ".join(map(str, missing_inputs)))

    reference_packets = rdpcap(str(args.reference))
    results = []
    for path in args.input:
        result = detect_deviations(
            reference_packets,
            rdpcap(str(path)),
            timing_tolerance_ms=args.timing_tolerance_ms,
        )
        item = {"input": str(path), **result}
        results.append(item)
        status = "ALERT" if result["flagged"] else "MATCH"
        alert_names = (
            ", ".join(result["alerts"])
            if result["alerts"]
            else "no signature change detected"
        )
        print(f"{status} {path.name}: {alert_names}")
        reference_count = result["details"]["packet_count"]["reference"]
        observed_count = result["details"]["packet_count"]["observed"]
        print(f"  packet count: {reference_count} -> {observed_count}")

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps({
            "reference": str(args.reference),
            "results": results,
        }, indent=2) + "\n", encoding="utf-8")
        print(f"saved results: {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
