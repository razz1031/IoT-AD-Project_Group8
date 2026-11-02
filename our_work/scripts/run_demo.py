#!/usr/bin/env python3
"""Generate five controlled PCAP variants and run the reference-signature demo.

Run from the repository root. This is a small offline demonstration, not the
authors' full IoT-AD implementation and not a maliciousness classifier.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from scapy.all import rdpcap

from our_work.scripts.baseline_signature_detector import detect_deviations
from our_work.scripts.pcap_modifier import main as make_variants


DISTURBANCES = {
    "delay": "inter_packet_timing_changed",
    "length": "packet_length_pattern_changed",
    "drop": "packets_removed_or_missing",
    "duplicate": "packets_duplicated_or_replayed",
    "tcp-flags": "tcp_flag_pattern_changed",
}


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reference",
        type=Path,
        default=Path("original/Dataset/Profile trace/Govee.pcap"),
        help="clean reference PCAP (default: the small bundled Govee capture)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("our_work/outputs/pcap_disturbances"),
        help="where to write the five variants and their manifests",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=Path("our_work/verification/demo-results.json"),
        help="JSON result report path",
    )
    parser.add_argument("--delay-ms", type=float, default=100.0)
    parser.add_argument("--append-hex", default="00")
    parser.add_argument("--every", type=int, default=10)
    parser.add_argument("--tcp-flags", default="R")
    parser.add_argument("--timing-tolerance-ms", type=float, default=10.0)
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="replace existing generated PCAPs/manifests with the same names",
    )
    return parser


def _display_path(path):
    """Use project-relative report paths when the file is inside this checkout."""
    resolved = path.resolve()
    try:
        return resolved.relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return str(resolved)


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    reference = args.reference.expanduser().resolve()
    if not reference.is_file():
        parser.error(f"reference PCAP not found: {reference}")
    if args.delay_ms <= 0 or args.every < 2 or args.timing_tolerance_ms < 0:
        parser.error(
            "delay-ms must be positive, every must be at least 2, and "
            "timing tolerance cannot be negative"
        )

    modifier_args = [
        "--input", str(reference),
        "--test", "all",
        "--output-dir", str(args.output_dir),
        "--delay-ms", str(args.delay_ms),
        "--append-hex", args.append_hex,
        "--every", str(args.every),
        "--tcp-flags", args.tcp_flags,
    ]
    if args.overwrite:
        modifier_args.append("--overwrite")
    make_variants(modifier_args)

    reference_packets = rdpcap(str(reference))
    cases = [{"name": "clean-reference", "path": reference}]
    cases.extend({
        "name": name,
        "path": args.output_dir / f"{reference.stem}.{name}.pcap",
    } for name in DISTURBANCES)

    results = []
    all_expected = True
    for case in cases:
        observed = rdpcap(str(case["path"]))
        result = detect_deviations(
            reference_packets,
            observed,
            timing_tolerance_ms=args.timing_tolerance_ms,
        )
        expected_alert = DISTURBANCES.get(case["name"])
        expected = (
            not result["flagged"]
            if expected_alert is None
            else expected_alert in result["alerts"]
        )
        all_expected = all_expected and expected
        item = {
            "case": case["name"],
            "input": _display_path(case["path"]),
            "expected_alert": expected_alert,
            "expected_behavior_observed": expected,
            **result,
        }
        results.append(item)
        if case["name"] == "clean-reference":
            clean_status = "no alert" if expected else result["alerts"]
            print(f"{'PASS' if expected else 'FAIL'} clean reference: {clean_status}")
        else:
            alert_text = ", ".join(result["alerts"]) or "no alert"
            print(f"{'PASS' if expected else 'FAIL'} {case['name']}: {alert_text}")

    report = {
        "reference": _display_path(reference),
        "prototype": "single-reference packet-event signature comparison",
        "summary": {
            "clean_reference_matched": results[0]["expected_behavior_observed"],
            "disturbances_flagged": sum(bool(item["flagged"]) for item in results[1:]),
            "disturbances_total": len(DISTURBANCES),
            "all_expected_behavior_observed": all_expected,
        },
        "limitations": [
            "One exact PCAP is used as the normal reference.",
            "This prototype does not determine whether a change is malicious.",
            "This is not the authors' full IoT-AD detector or a published-accuracy reproduction.",
            "The generated changes are known synthetic disturbances, not ground-truth attacks.",
        ],
        "results": results,
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"report: {args.report}")
    print("scope: controlled changes against one clean reference; not attack accuracy")
    return 0 if all_expected else 1


if __name__ == "__main__":
    raise SystemExit(main())
