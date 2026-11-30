"""Prepare a bounded, publisher-labeled MUD TCP SYN replication sample.

Raw downloads stay in the existing ignored extraction output directory.
Source URLs, workbook cells, selection rules and limits are in our_work/reports/MUD_REPRODUCTION.md.
"""

import argparse
from collections import Counter
import csv
from decimal import Decimal
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
from tempfile import TemporaryDirectory
import zipfile

from .pcap_modifier import sha256

ROOT = Path(__file__).resolve().parents[2]
DEVICES = {"ec:1a:59:79:f4:89": ("WEMO Power Switch", "192.168.1.223", 49153),
           "00:16:6c:ab:6b:88": ("Samsung Camera", "192.168.1.248", 49152)}
FIELDS = ["frame.number", "frame.time_epoch", "eth.src", "eth.dst", "ip.src", "ip.dst",
          "frame.len", "tcp.port", "tcp.flags", "tcp.dstport"]
COLUMNS = ["Time", "SourceIP", "DestinationIP", "Length", "DestinationPort", "FlagValue",
           "Label", "SourceCapture", "SourceFrame", "Device", "Episode"]


def complete_prefix(source, target):
    data = source.read_bytes()
    if data[:4] != b"\x0a\x0d\x0d\x0a":
        raise ValueError("Expected publisher PCAPNG file")
    endian = {b"\x4d\x3c\x2b\x1a": "<", b"\x1a\x2b\x3c\x4d": ">"}[data[8:12]]
    end = 0
    while end + 8 <= len(data):
        length = struct.unpack_from(endian + "I", data, end + 4)[0]
        if length < 12 or length % 4:
            raise ValueError("Invalid PCAPNG block")
        if end + length > len(data):
            break
        if struct.unpack_from(endian + "I", data, end + length - 4)[0] != length:
            raise ValueError("Invalid PCAPNG block trailer")
        end += length
    target.write_bytes(data[:end])
    return len(data) - end


def selected_capture(source, target, numbers, tshark):
    # editcap limits the number of selection arguments. Batch them, preserving
    # source order, then concatenate without sorting or altering packet times.
    tools = Path(tshark).parent
    with TemporaryDirectory(prefix="mud-selected-") as directory:
        parts = []
        for start in range(0, len(numbers), 400):
            part = Path(directory) / f"{start}.pcapng"
            subprocess.run([str(tools / "editcap"), "-r", str(source), str(part),
                            *numbers[start:start + 400]], check=True)
            count = subprocess.check_output([tshark, "-r", str(part), "-T", "fields", "-e", "frame.number"], text=True)
            assert len(count.splitlines()) == len(numbers[start:start + 400])
            parts.append(str(part))
        subprocess.run([str(tools / "mergecap"), "-a", "-w", str(target), *parts], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=ROOT / "our_work/outputs/pcap_extraction/mud/raw")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "our_work/data/mud")
    parser.add_argument("--tshark", default="/opt/homebrew/bin/tshark")
    args = parser.parse_args()
    args.data_dir.mkdir(parents=True, exist_ok=True)
    raw = args.raw_dir
    episodes = []
    with zipfile.ZipFile(raw / "annotations.zip") as archive:
        for mac, (name, ip, port) in DEVICES.items():
            member = next(p for p in archive.namelist() if p.endswith(mac.replace(":", "") + ".csv"))
            for line, row in enumerate(csv.reader(archive.read(member).decode().splitlines()), 1):
                match = re.fullmatch(r"TcpSynDevice(1|10|100)L2D", row[-1])
                if match:
                    assert f"localTcpPort{port}" in "|".join(row[2:-1])
                    episodes.append(dict(mac=mac, device=name, ip=ip, port=port, start=row[0],
                                         end=row[1], rate=int(match[1]), member=member, line=line))
    assert len(episodes) == 6
    samples = {"train": [], "test": []}
    eligible, selected = Counter(), Counter()
    sources = {}
    jobs = [("18-05-28.prefix.pcap", "train"), ("18-05-29.prefix.pcap", "test"), ("18-06-01.pcap", None)]
    for filename, normal_split in jobs:
        source = raw / filename
        sources[filename] = {"bytes": source.stat().st_size, "sha256": sha256(source)}
        sources[filename]["url"] = ("https://iotanalytics.unsw.edu.au/anomaly-data/pcap/" +
                                    ("benign/" + filename.replace(".prefix", "") if normal_split
                                     else "AttackAndBenign/" + filename))
        if normal_split:
            assert source.stat().st_size == 67108864
            sources[filename]["http_range"] = "bytes=0-67108863"
            target = raw / (filename + ".complete.pcapng")
            sources[filename]["incomplete_tail_bytes_discarded"] = complete_prefix(source, target)
        else:
            assert source.stat().st_size == 2874852804
            target = source
        expression = "tcp && ip && (" + " || ".join(f"eth.addr=={m}" for m in DEVICES) + ")"
        command = [args.tshark, "-r", str(target), "-Y", expression, "-T", "fields",
                   "-E", "header=y", "-E", "occurrence=f"]
        for field in FIELDS:
            command += ["-e", field]
        candidates = raw / (filename + ".tsv")
        print("Extracting", filename, flush=True)
        with candidates.open("w") as stream:
            subprocess.run(command, stdout=stream, stderr=subprocess.PIPE, text=True, check=True)
        with candidates.open() as stream:
            for p in csv.DictReader(stream, delimiter="\t"):
                if not all(p[k] for k in ["frame.time_epoch", "ip.src", "ip.dst", "frame.len", "tcp.port", "tcp.flags"]):
                    continue
                if normal_split:
                    matches = [(m, info) for m, info in DEVICES.items()
                               if m in (p["eth.src"], p["eth.dst"]) and info[1] in (p["ip.src"], p["ip.dst"])]
                    if len(matches) != 1:
                        continue
                    mac, (device, _, _) = matches[0]
                    split, label, episode, cap = normal_split, 1, filename + ":" + mac, 200
                else:
                    matches = [e for e in episodes if Decimal(e["start"]) <= Decimal(p["frame.time_epoch"]) <= Decimal(e["end"])
                               and p["eth.dst"] == e["mac"] and p["ip.src"] == "192.168.1.205"
                               and p["ip.dst"] == e["ip"] and int(p["tcp.dstport"]) == e["port"]
                               and int(p["tcp.flags"], 16) == 2]
                    if len(matches) != 1:
                        continue
                    e = matches[0]
                    device, label = e["device"], 0
                    split = "test" if e["rate"] == 100 else "train"
                    episode, cap = e["mac"] + ":" + str(e["rate"]), 200 if split == "test" else 100
                eligible[episode] += 1
                if selected[episode] == cap:
                    continue
                selected[episode] += 1
                samples[split].append([p["frame.time_epoch"], p["ip.src"], p["ip.dst"], p["frame.len"],
                                       p["tcp.port"], p["tcp.flags"], label, filename, p["frame.number"], device, episode])
    files = {}
    for split, rows in samples.items():
        assert Counter(row[6] for row in rows) == {0: 400, 1: 400}
        path = args.data_dir / f"{split}.csv"
        with path.open("w", newline="") as stream:
            writer = csv.writer(stream); writer.writerow(COLUMNS); writer.writerows(rows)
        files[path.name] = sha256(path)
    for name in ("annotations.zip", "attackinfo.xlsx"):
        shutil.copy2(raw / name, args.data_dir / name)
        files[name] = sha256(args.data_dir / name)
    for filename in sources:
        rows = sorted([r for split in samples.values() for r in split if r[7] == filename],
                      key=lambda r: int(r[8]))
        source = raw / (filename + ".complete.pcapng" if ".prefix." in filename else filename)
        target = args.data_dir / (filename + ".selected.pcapng")
        selected_capture(source, target, [r[8] for r in rows], args.tshark)
        files[target.name] = sha256(target)
    manifest = dict(publisher="https://iotanalytics.unsw.edu.au/attack-data.html", sources=sources,
                    files_sha256=files, label_ids={"anomaly": 0, "benign": 1}, episodes=episodes,
                    eligible_by_group=dict(eligible), selected_by_group=dict(selected),
                    workbook_devices="Attacks!A3:E4", workbook_attacker="Experiments!A29:K31",
                    rule="Normal: publisher benign recording and device MAC/IP. Attack: annotated window, target MAC/IP/port, attacker IP, SYN-only.",
                    selection="First eligible frames per group; caps fixed before fitting", sample_rows_per_split=800)
    (args.data_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("Saved", args.data_dir, flush=True)


if __name__ == "__main__":
    main()
