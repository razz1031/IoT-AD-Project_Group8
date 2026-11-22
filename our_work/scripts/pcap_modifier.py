#!/usr/bin/env python3
"""Create separate, reproducible disturbed copies of a PCAP for IoT-AD tests.

This tool edits offline recordings only. It never overwrites the source capture.
Each disturbance starts from a fresh copy of the input packets.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from scapy.all import IP, IPv6, Raw, TCP, UDP, rdpcap, wrpcap


def copy_packets(packets):
    """Copy packet layers so a test cannot modify the input packet list."""
    return [packet.copy() for packet in packets]


def delay_interpacket_gaps(packets, delay_ms: float):
    """Add delay_ms to each gap by moving packet i forward by i * delay_ms."""
    if delay_ms <= 0:
        raise ValueError("delay-ms must be greater than zero")

    changed = copy_packets(packets)
    step = delay_ms / 1000.0
    changed_indices = []
    for index, packet in enumerate(changed):
        if index:
            packet.time = float(packet.time) + index * step
            changed_indices.append(index + 1)  # Human-friendly, one-based index.
    return changed, changed_indices, []


def _recalculate_lengths_and_checksums(packet):
    """Ask Scapy to calculate network and transport lengths/checksums on write."""
    for layer, fields in (
        (IP, ("len", "chksum")),
        (IPv6, ("plen",)),
        (TCP, ("chksum",)),
        (UDP, ("len", "chksum")),
    ):
        if packet.haslayer(layer):
            for field in fields:
                if field in packet[layer].fields:
                    delattr(packet[layer], field)


def append_payload_bytes(packets, extra_bytes: bytes):
    """Append bytes to each IP packet and refresh generated lengths/checksums."""
    if not extra_bytes:
        raise ValueError("append-hex must contain at least one byte")

    changed = copy_packets(packets)
    changed_indices = []
    skipped_indices = []
    for index, packet in enumerate(changed, start=1):
        if not (packet.haslayer(IP) or packet.haslayer(IPv6)) or not (
            packet.haslayer(TCP) or packet.haslayer(UDP)
        ):
            skipped_indices.append(index)
            continue

        if packet.haslayer(Raw):
            packet[Raw].load = bytes(packet[Raw].load) + extra_bytes
        else:
            packet.add_payload(Raw(load=extra_bytes))
        _recalculate_lengths_and_checksums(packet)
        # A PCAP record stores wire length separately from serialized bytes.
        if packet.wirelen is not None:
            packet.wirelen += len(extra_bytes)
        changed_indices.append(index)
    return changed, changed_indices, skipped_indices


def remove_every_nth_packet(packets, every_n: int):
    """Remove packet indices N, 2N, 3N ... (using one-based numbering)."""
    if every_n < 2:
        raise ValueError("every must be 2 or greater")

    changed = copy_packets(packets)
    removed_indices = [i for i in range(1, len(changed) + 1) if i % every_n == 0]
    removed = set(removed_indices)
    return [p for i, p in enumerate(changed, start=1) if i not in removed], removed_indices, []


def duplicate_every_nth_packet(packets, every_n: int):
    """Repeat packet indices N, 2N, 3N ... immediately after each original."""
    if every_n < 2:
        raise ValueError("every must be 2 or greater")

    changed = copy_packets(packets)
    output = []
    duplicated_indices = []
    for index, packet in enumerate(changed, start=1):
        output.append(packet)
        if index % every_n == 0:
            output.append(packet.copy())
            duplicated_indices.append(index)
    return output, duplicated_indices, []


def set_tcp_flags(packets, flags: str):
    """Set a documented Scapy TCP flag string on every TCP packet."""
    flags = flags.strip().upper()
    allowed = set("FSRPAUEC")
    if not flags or any(flag not in allowed for flag in flags):
        raise ValueError("tcp-flags must use Scapy TCP flag letters: F,S,R,P,A,U,E,C")
    if len(set(flags)) != len(flags):
        raise ValueError("tcp-flags cannot repeat a letter")

    changed = copy_packets(packets)
    changed_indices = []
    skipped_indices = []
    for index, packet in enumerate(changed, start=1):
        if not packet.haslayer(TCP):
            skipped_indices.append(index)
            continue
        packet[TCP].flags = flags
        if "chksum" in packet[TCP].fields:
            del packet[TCP].chksum
        changed_indices.append(index)
    return changed, changed_indices, skipped_indices


COMBINED_EDIT = "length-and-tcp-flags"
ALL_EDITS = "combined-all"

DISTURBANCES: dict[str, tuple[Callable, str]] = {
    "delay": (delay_interpacket_gaps, "increase each inter-packet gap"),
    "length": (append_payload_bytes, "append bytes to IP packets"),
    "drop": (remove_every_nth_packet, "remove every Nth packet"),
    "duplicate": (duplicate_every_nth_packet, "duplicate every Nth packet"),
    "tcp-flags": (set_tcp_flags, "set the TCP flags on TCP packets"),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def transform_packets(name: str, source_packets, args):
    """Apply the named condition to a fresh packet copy."""
    if name == ALL_EDITS:
        modified = source_packets
        source_indices = list(range(1, len(source_packets) + 1))
        changed_sources = set()
        parameters = {}
        edit_order = ["delay", "length", "tcp-flags", "drop", "duplicate"]
        for step in edit_order:
            (modified, selected, _), step_parameters = transform_packets(step, modified, args)
            changed_sources.update(source_indices[index - 1] for index in selected)
            selected = set(selected)
            if step == "drop":
                source_indices = [source for index, source in enumerate(source_indices, 1)
                                  if index not in selected]
            elif step == "duplicate":
                source_indices = [source for index, source in enumerate(source_indices, 1)
                                  for _ in range(1 + (index in selected))]
            parameters.update(step_parameters)
        parameters["edit_order"] = edit_order
        parameters["source_packet_indices_1_based"] = source_indices
        skipped = sorted(set(range(1, len(source_packets) + 1)) - changed_sources)
        return (modified, sorted(changed_sources), skipped), parameters
    if name == COMBINED_EDIT:
        (padded, length_selected, length_skipped), length_params = transform_packets(
            "length", source_packets, args
        )
        (modified, flags_selected, flags_skipped), flags_params = transform_packets(
            "tcp-flags", padded, args
        )
        selected = sorted(set(length_selected) | set(flags_selected))
        skipped = sorted(set(length_skipped) & set(flags_skipped))
        return (modified, selected, skipped), {
            **length_params, **flags_params, "edit_order": ["length", "tcp-flags"],
        }
    if name == "delay":
        return delay_interpacket_gaps(source_packets, args.delay_ms), {
            "delay_ms_added_to_each_gap": args.delay_ms,
        }
    if name == "length":
        try:
            extra_bytes = bytes.fromhex(args.append_hex)
        except ValueError as error:
            raise ValueError("append-hex must be valid even-length hexadecimal") from error
        return append_payload_bytes(source_packets, extra_bytes), {
            "appended_hex": extra_bytes.hex(),
            "appended_byte_count": len(extra_bytes),
        }
    if name == "drop":
        return remove_every_nth_packet(source_packets, args.every), {
            "every_nth_packet_removed": args.every,
        }
    if name == "duplicate":
        return duplicate_every_nth_packet(source_packets, args.every), {
            "every_nth_packet_duplicated": args.every,
        }
    if name == "tcp-flags":
        return set_tcp_flags(source_packets, args.tcp_flags), {
            "tcp_flags_set_to": args.tcp_flags.upper(),
        }
    raise ValueError(f"Unknown disturbance: {name}")


def write_test_capture(name: str, source_path: Path, source_packets, output_dir: Path, args):
    (packets, selected_indices, skipped_indices), parameters = transform_packets(
        name, source_packets, args
    )
    output_path = output_dir / f"{source_path.stem}.{name}.pcap"
    manifest_path = output_dir / f"{source_path.stem}.{name}.manifest.json"
    if output_path.resolve() == source_path.resolve():
        raise ValueError("Output path must not be the original capture")
    if not args.overwrite and (output_path.exists() or manifest_path.exists()):
        raise FileExistsError(
            f"{output_path} already exists; choose another output directory or use --overwrite"
        )

    wrpcap(str(output_path), packets)
    manifest = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_pcap": str(source_path),
        "source_sha256": sha256(source_path),
        "output_pcap": output_path.name,
        "output_sha256": sha256(output_path),
        "disturbance": name,
        "description": ("apply delay, padding, RST, dropping, and duplication" if name == ALL_EDITS
                        else "append bytes and then set TCP flags" if name == COMBINED_EDIT
                        else DISTURBANCES[name][1]),
        "parameters": parameters,
        "packet_count_before": len(source_packets),
        "packet_count_after": len(packets),
        "selected_packet_indices_1_based": selected_indices,
        "skipped_packet_indices_1_based": skipped_indices,
        "random_seed": None,
        "label_warning": (
            "This is a synthetic traffic modification. It does not by itself make a packet "
            "malicious or establish a ground-truth anomaly label."
        ),
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(
        f"{name}: {len(source_packets)} -> {len(packets)} packets; "
        f"changed {len(selected_indices)}; skipped {len(skipped_indices)}; "
        f"saved {output_path}"
    )


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="source .pcap/.pcapng file")
    parser.add_argument(
        "--test",
        required=True,
        choices=[*DISTURBANCES, "all", ALL_EDITS],
        help="one edit, all five separately, or combined-all in one copy",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("our_work/outputs/pcap_disturbances"),
        help="directory for modified captures and JSON manifests",
    )
    parser.add_argument("--delay-ms", type=float, default=100.0, help="extra time per packet gap")
    parser.add_argument("--append-hex", default="00", help="bytes to append for length test (hex)")
    parser.add_argument("--every", type=int, default=10, help="remove/duplicate every Nth packet")
    parser.add_argument("--tcp-flags", default="R", help="TCP flag letters for flag-change test")
    parser.add_argument(
        "--overwrite", action="store_true", help="replace outputs with the same names"
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    source_path = args.input.expanduser().resolve()
    if not source_path.is_file():
        raise FileNotFoundError(f"Input PCAP not found: {source_path}")
    if source_path.suffix.lower() not in {".pcap", ".pcapng", ".cap"}:
        raise ValueError("Input file must end in .pcap, .pcapng, or .cap")

    source_packets = rdpcap(str(source_path))
    if not source_packets:
        raise ValueError("Input capture contains no packets")
    args.output_dir.mkdir(parents=True, exist_ok=True)

    names = list(DISTURBANCES) if args.test == "all" else [args.test]
    for name in names:
        write_test_capture(name, source_path, source_packets, args.output_dir, args)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, FileExistsError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(2)
