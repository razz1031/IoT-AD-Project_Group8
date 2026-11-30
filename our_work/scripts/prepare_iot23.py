"""Extract released packet features and join IoT-23's published flow labels. Reads packets from a recording using TShark"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

from .pcap_modifier import sha256


PACKET_FIELDS = (
    "frame.number", "frame.time_epoch", "ip.src", "ip.dst", "frame.len",
    "tcp.port", "tcp.flags", "tcp.srcport", "tcp.dstport",
)
FEATURES = ("DestinationPort", "Length", "FlagValue")


def read_packets(capture, tshark):
    """Return one record per frame, including frames with missing TCP fields."""
    command = [tshark, "-r", str(capture), "-T", "fields", "-2"]
    for field in PACKET_FIELDS:
        command.extend(("-e", field))
    command.extend(("-E", "header=y", "-E", "occurrence=f"))
    output = subprocess.check_output(command, text=True)
    records = list(csv.DictReader(output.splitlines(), delimiter="\t"))
    for number, record in enumerate(records, 1):
        if record["frame.number"] != str(number):
            raise ValueError(f"Unexpected frame numbering in {capture}")
    if not records:
        raise ValueError(f"No frames found in {capture}")
    return records


def feature_vector(packet):
    """Use the released first TCP port and full frame length with numeric flags."""
    port = packet["tcp.port"]
    length = packet["frame.len"]
    flags = packet["tcp.flags"]
    if not (port and length and flags):
        return None
    return (int(port), int(length), int(flags, 16))


def flow_key(src, sport, dst, dport):
    """Canonicalize endpoints so response packets join the same TCP connection."""
    return tuple(sorted(((src, sport), (dst, dport))))


def read_labels(path):
    """Read time intervals from IoT-23's labeled Zeek log, including zero duration."""
    flows = defaultdict(list)
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        fields = line.split()
        if len(fields) != 23:
            raise ValueError(f"Unexpected IoT-23 row in {path}")
        timestamp, uid, src, sport, dst, dport, protocol, _, duration = fields[:9]
        label = fields[-2].lower()
        if protocol != "tcp" or label not in {"benign", "malicious"}:
            continue
        start = Decimal(timestamp)
        end = start + (Decimal(duration) if duration != "-" else Decimal(0))
        flows[flow_key(src, sport, dst, dport)].append((start, end, uid, label))
    return flows


def select_labels(packets, flows):
    """Match complete IPv4/TCP packets to exactly one published connection."""
    selected = {}
    counts = Counter()
    epsilon = Decimal("0.000001")  # Allow one microsecond of timestamp rounding.
    for index, packet in enumerate(packets, 1):
        src, dst = packet["ip.src"], packet["ip.dst"]
        sport, dport = packet["tcp.srcport"], packet["tcp.dstport"]
        if not (src and dst and sport and dport and feature_vector(packet)):
            counts["outside_complete_ipv4_tcp"] += 1
            continue
        timestamp = Decimal(packet["frame.time_epoch"])
        candidates = [
            (uid, label)
            for start, end, uid, label in flows.get(flow_key(src, sport, dst, dport), ())
            if start - epsilon <= timestamp <= end + epsilon
        ]
        if len(candidates) == 1:
            selected[index] = candidates[0]
            counts[candidates[0][1]] += 1
        else:
            counts["ambiguous" if candidates else "unmatched"] += 1
    return selected, counts


def prepare(capture, labels, output, tshark, limit_per_class=500):
    """Make a compact PCAP excerpt and a label manifest with raw frame provenance."""
    packets = read_packets(capture, tshark)
    if labels is None:
        # Use this only for a source explicitly documented as a benign capture.
        selected = {
            index: (None, "benign")
            for index, packet in enumerate(packets, 1)
            if packet["ip.src"] and packet["ip.dst"] and feature_vector(packet)
        }
        counts = {"benign": len(selected), "excluded": len(packets) - len(selected)}
    else:
        selected, counts = select_labels(packets, read_labels(labels))
    if not selected or limit_per_class < 1:
        raise ValueError(f"{capture} needs eligible rows and a positive sampling limit")

    # Take equally spaced indices within each class to cover the full session.
    sampled = {}
    for label in ("benign", "malicious"):
        eligible = [index for index, entry in selected.items() if entry[1] == label]
        size = min(limit_per_class, len(eligible))
        for offset in range(size):
            index = eligible[(2 * offset + 1) * len(eligible) // (2 * size)]
            sampled[index] = selected[index]
    selected = dict(sorted(sampled.items()))
    output.parent.mkdir(parents=True, exist_ok=True)
    sidecar = output.with_suffix(".json")
    if output.exists() or sidecar.exists():
        raise FileExistsError(f"Choose a fresh output path for {output}")

    # The filter selects raw frames in capture order, without changing their bytes.
    numbers = ", ".join(str(index) for index in selected)
    subprocess.run(
        [tshark, "-r", str(capture), "-Y", f"frame.number in {{{numbers}}}",
         "-F", "pcap", "-w", str(output)],
        check=True,
    )
    subset = read_packets(output, tshark)
    expected = [feature_vector(packets[index - 1]) for index in selected]
    if [feature_vector(packet) for packet in subset] != expected:
        raise ValueError("Features changed while exporting the labeled excerpt")
    manifest = {
        "source_capture_sha256": sha256(capture),
        "source_labels_sha256": sha256(labels) if labels is not None else None,
        "label_basis": "Zeek flow match" if labels is not None else "publisher benign capture",
        "limit_per_class": limit_per_class,
        "pcap_sha256": sha256(output),
        "source_counts": {"frames": len(packets), **counts},
        "labels": [
            {"source_frame": index, "flow_uid": uid, "class": label}
            for index, (uid, label) in selected.items()
        ],
    }
    sidecar.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"{capture.name}: {dict(counts)}; wrote {len(subset)} matched frames")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("output", type=Path)
    labels = parser.add_mutually_exclusive_group(required=True)
    labels.add_argument("--labels", type=Path, help="published IoT-23 labeled log")
    labels.add_argument("--benign-capture", action="store_true",
                        help="publisher documents the entire input as benign")
    parser.add_argument("--tshark", default="tshark")
    parser.add_argument("--limit-per-class", default=500, type=int)
    args = parser.parse_args()
    prepare(args.capture, args.labels, args.output, args.tshark, args.limit_per_class)


if __name__ == "__main__":
    main()
