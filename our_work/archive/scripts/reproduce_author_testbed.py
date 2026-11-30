"""Run the released kNN trainer on three supplied testbed device profiles.

Labels identify the source device, not normal/malicious traffic. See
our_work/archive/reports/ORIGINAL_TESTBED_REPRODUCTION.md for the paper-comparison limits.
"""

import argparse
from collections import Counter
import contextlib
import csv
import hashlib
import json
import os
from pathlib import Path
import pickle
import runpy
import subprocess
import sys

import numpy as np
import sklearn
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier


ROOT = Path(__file__).resolve().parents[3]
PROFILES = [("PlugTkn.pcap", "192.168.1.4", 1),
            ("PlugWM.pcap", "192.168.1.5", 2), ("bulb1.pcap", "192.168.1.26", 3)]
FIELDS = ["frame.time_epoch", "ip.src", "ip.dst", "frame.len", "tcp.port", "tcp.flags",
          "frame.number", "tcp.srcport", "tcp.dstport"]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    # The original encoder enumerates sets for uncommon flags. Fix both seeds.
    if os.environ.get("PYTHONHASHSEED") != "0":
        os.execve(sys.executable, [sys.executable, str(Path(__file__).resolve()), *sys.argv[1:]],
                  {**os.environ, "PYTHONHASHSEED": "0"})
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tshark", default="/opt/homebrew/bin/tshark")
    parser.add_argument("--probe-anomaly", action="store_true",
                        help="Report predictions on supplied anomaly.pcap without inventing truth labels")
    parser.add_argument("--output-dir", type=Path,
                        default=ROOT / "our_work/outputs/pcap_extraction/author-testbed")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    rows, origins, sources = [], [], []
    for filename, ip, label in PROFILES:
        capture = ROOT / "original/Dataset/Profile trace" / filename
        command = [args.tshark, "-r", str(capture), "-2", "-Y", f"ip.addr=={ip}",
                   "-T", "fields", "-E", "separator=,", "-E", "occurrence=f"]
        for field in FIELDS:
            command += ["-e", field]
        packets = list(csv.reader(subprocess.check_output(command, text=True).splitlines()))
        if not packets or any(len(p) != len(FIELDS) for p in packets):
            raise ValueError(f"Unexpected extraction rows: {filename}")
        for packet in packets:
            rows.append(packet[:6] + [label])
            origins.append({"capture": filename, "frame": int(packet[6]),
                            "flow": (filename, tuple(sorted(((packet[1], packet[7]),
                                                              (packet[2], packet[8])))))})
        sources.append({"capture": str(capture.relative_to(ROOT)), "sha256": digest(capture),
                        "device_ip": ip, "device_label": label, "filtered_rows": len(packets),
                        "complete_tcp_rows": sum(all(p[:6]) for p in packets)})
    with (output / "pptp.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Time", "SourceIP", "DestinationIP", "Length",
                         "DestinationPort", "FlagValue", "Label"])
        writer.writerows(rows)
    os.environ.update(MPLBACKEND="Agg", MPLCONFIGDIR=str(output / "matplotlib"))
    os.chdir(output)
    np.random.seed(8)
    trainer = ROOT / "original/trainandtest.py"
    with (output / "original-trainer.log").open("w") as log, contextlib.redirect_stdout(log):
        result = runpy.run_path(str(trainer), run_name="__main__")
    train, test = result["X_train"], result["X_test"]
    truth, prediction = result["y_test"], result["clf"].predict(test)
    train_ids, test_ids = set(train.index), set(test.index)
    assert not train_ids & test_ids
    source_ids = [(o["capture"], o["frame"]) for o in origins]
    assert len(source_ids) == len(set(source_ids))
    with (output / "KNeighbor_profilesMonIoT.pkl").open("rb") as stream:
        saved = pickle.load(stream)  # Generated locally by the unchanged trainer above.
    assert np.array_equal(prediction, saved.predict(test))
    sweep = {}
    for k in (1, 3, 5, 7, 9):
        model = KNeighborsClassifier(n_neighbors=k).fit(train, result["y_train"])
        sweep[str(k)] = float(model.score(test, truth))
    # Validation's hardcoded artifact name targets RF, but this trainer saves kNN.
    # Change only that filename in a generated copy; preserve original/ unchanged.
    validation = ROOT / "original/validation.py"
    text = validation.read_text()
    expected = "'RandomForest'+ '_' + 'profiles'+'pingpong' + '.pkl'"
    assert text.count(expected) == 1
    fixed = output / "validation-model-path.py"
    fixed.write_text(text.replace(expected, "'KNeighbor_profilesMonIoT.pkl'"))
    with (output / "original-validation.log").open("w") as log, contextlib.redirect_stdout(log):
        checked = runpy.run_path(str(fixed), run_name="__main__")
    assert np.array_equal(checked["prediction"], saved.predict(result["X"]))
    counts = Counter(map(int, truth))
    train_flows = {origins[i]["flow"] for i in train_ids}
    test_flows = {origins[i]["flow"] for i in test_ids}
    signatures = {tuple(x) for x in train.to_numpy()}
    report = {
        "task": "Device-profile classification with the supplied testbed data; not verified anomaly accuracy",
        "label_provenance": "Device-IP filters from original/DeviceProfileTrain.py; manual IDs 1/2/3 by source profile",
        "sources": sources, "input_rows": len(rows), "complete_rows": len(result["df"]),
        "training_rows": len(train), "test_rows": len(test), "seed": 8, "python_hash_seed": 0,
        "trainer_sha256": digest(trainer), "input_csv_sha256": digest(output / "pptp.csv"),
        "sklearn_version": sklearn.__version__, "numpy_version": np.__version__,
        "python_version": sys.version.split()[0],
        "tshark_version": subprocess.check_output([args.tshark, "--version"], text=True).splitlines()[0],
        "estimator": type(saved).__name__,
        "features": list(train.columns), "accuracy": float(accuracy_score(truth, prediction)),
        "correct": int(sum(truth.to_numpy() == prediction)), "incorrect": int(sum(truth.to_numpy() != prediction)),
        "class_order": [1, 2, 3], "confusion_matrix": confusion_matrix(truth, prediction, labels=[1, 2, 3]).tolist(),
        "classification_report": classification_report(truth, prediction, output_dict=True, zero_division=0),
        "majority_class_accuracy": max(counts.values()) / len(test), "k_sweep_same_split": sweep,
        "source_frame_overlap": 0, "flows_shared_across_random_split": len(train_flows & test_flows),
        "test_rows_with_signature_seen_in_train": sum(tuple(x) in signatures for x in test.to_numpy()),
        "validation_rows_matching_saved_model": len(checked["prediction"]),
        "validation_fix": "Generated copy changes only hardcoded model filename from RF to actual saved kNN",
        "train_indices_sha256": hashlib.sha256(json.dumps(sorted(map(int, train_ids))).encode()).hexdigest(),
        "test_indices_sha256": hashlib.sha256(json.dumps(sorted(map(int, test_ids))).encode()).hexdigest(),
        "flag_encoding": {flag: sorted(set(int(result["df"].loc[i, "FlagValue"])
                                          for i, row in enumerate(rows)
                                          if row[5] == flag and i in result["df"].index))
                          for flag in sorted({r[5] for r in rows if r[5]})},
    }
    if args.probe_anomaly:
        capture = ROOT / "original/Dataset/Profile trace/anomaly.pcap"
        command = [args.tshark, "-r", str(capture), "-2", "-T", "fields",
                   "-E", "separator=,", "-E", "occurrence=f"]
        for field in FIELDS:
            command += ["-e", field]
        packets = list(csv.reader(subprocess.check_output(command, text=True).splitlines()))
        complete = [p for p in packets if all(p[3:6])]
        encodable = [p for p in complete if p[5] in report["flag_encoding"]]
        import pandas as pd
        features = pd.DataFrame([(int(p[4]), int(p[3]), report["flag_encoding"][p[5]][0])
                                 for p in encodable], columns=train.columns)
        counts = Counter(map(int, saved.predict(features)))
        report["unlabeled_anomaly_probe"] = {
            "capture": str(capture.relative_to(ROOT)), "sha256": digest(capture),
            "frames": len(packets), "complete_tcp_rows": len(complete),
            "scored_rows": len(encodable), "unseen_flag_rows_not_scored": len(complete) - len(encodable),
            "fitted_classes": list(map(int, saved.classes_)), "prediction_counts": dict(counts),
            "anomaly_class_0_predictions": counts[0],
            "frames_with_selected_device_ip": sum(any(ip in p[1:3] for _, ip, _ in PROFILES) for p in packets),
            "ground_truth_available": False, "accuracy_computed": False,
            "interpretation": "Predictions only. No learned class 0/rejection rule in this fit; filename is not truth.",
        }
        print("Unlabeled probe:", report["unlabeled_anomaly_probe"])
    (output / "results.json").write_text(json.dumps(report, indent=2) + "\n")
    with (output / "test-predictions.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["input_index", "source_capture", "source_frame", "true_device", "predicted_device"])
        for index, actual, predicted in zip(test.index, truth, prediction):
            origin = origins[index]
            writer.writerow([index, origin["capture"], origin["frame"], actual, predicted])
    print(f"Original kNN: {report['correct']}/{len(test)} correct ({report['accuracy']:.2%}); device classification")
    print("Confusion matrix:", report["confusion_matrix"])
    print("k sweep:", sweep)
    print("Validation predictions checked:", report["validation_rows_matching_saved_model"])
    print("Report:", output / "results.json")


if __name__ == "__main__":
    main()
