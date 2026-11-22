"""Fit a fixed packet classifier and compare paired offline PCAP disturbances."""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter
from decimal import Decimal
from pathlib import Path

from scapy.all import rdpcap
from sklearn import __version__ as sklearn_version
from sklearn.metrics import confusion_matrix, f1_score
from sklearn.neighbors import KNeighborsClassifier

from .author_models import SEED, fit_rebuilt_forest, fit_released_knn
from .pcap_modifier import ALL_EDITS, COMBINED_EDIT, DISTURBANCES, sha256, write_test_capture
from .prepare_iot23 import FEATURES, feature_vector, read_packets


DATA = Path(__file__).resolve().parents[1] / "data" / "iot23"
TRAIN = ("20-1", "4-1")
TEST = ("21-1", "7-3")
CLASSES = ("benign", "malicious")


def load_labeled_capture(path, tshark):
    """Check provenance before aligning the label manifest to the PCAP rows."""
    manifest = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
    if manifest["pcap_sha256"] != sha256(path):
        raise ValueError(f"Capture hash does not match its label manifest: {path}")
    rows = read_packets(path, tshark)
    features = [feature_vector(row) for row in rows]
    labels = [entry["class"] for entry in manifest["labels"]]
    if len(features) != len(labels) or None in features or set(labels) - set(CLASSES):
        raise ValueError(f"Invalid packet/label alignment for {path}")
    times = [Decimal(row["frame.time_epoch"]) for row in rows]
    return features, labels, manifest, times


def source_indices(name, size, selected):
    """Trace variant rows to one-based positions in the clean excerpt."""
    indices = range(1, size + 1)
    selected = set(selected)
    if name == "drop":
        return [index for index in indices if index not in selected]
    if name == "duplicate":
        return [index for index in indices for _ in range(1 + (index in selected))]
    return list(indices)


def scores(labels, predictions):
    tn, fp, fn, tp = map(int, confusion_matrix(labels, predictions, labels=CLASSES).ravel())
    return {
        "packets": len(labels),
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "tp": tp,
        "accuracy": (tn + tp) / len(labels),
        "false_positive_rate": fp / (fp + tn) if fp + tn else None,
        "malicious_recall": tp / (tp + fn) if tp + fn else None,
        "malicious_f1": float(f1_score(labels, predictions, pos_label="malicious", zero_division=0)),
    }


def compare_capture(path, source, model, args):
    """Score one clean capture and its variants while holding the model fixed."""
    features, labels, _, times = source
    complete = [index for index, vector in enumerate(features) if vector is not None]
    if not complete:
        raise ValueError(f"No complete classifier inputs in {path}")
    clean = dict(zip(complete, model.predict([features[index] for index in complete]).tolist()))
    cases = {}
    packets = rdpcap(str(path))
    selected_test = getattr(args, "test", "all")
    names = list(DISTURBANCES) if selected_test == "all" else [selected_test]
    if args.include_combined_edit:
        names.append(COMBINED_EDIT)
    if getattr(args, "include_combined_all", False):
        names.append(ALL_EDITS)
    for name in names:
        write_test_capture(name, path, packets, args.output_dir, args)
        stem = f"{path.stem}.{name}"
        variant = args.output_dir / f"{stem}.pcap"
        manifest = json.loads((args.output_dir / f"{stem}.manifest.json").read_text())
        indices = manifest["parameters"].get("source_packet_indices_1_based")
        if indices is None:
            indices = source_indices(name, len(features), manifest["selected_packet_indices_1_based"])
        rows = read_packets(variant, args.tshark)
        observed = [feature_vector(row) for row in rows]
        if len(indices) != len(observed):
            raise ValueError(f"Unexpected packet/feature alignment in {variant}")

        # Score each original identity once. Duplicates still count as extra frames.
        by_source = {}
        for index, vector, row in zip(indices, observed, rows):
            expected = features[index - 1]
            expected_time = times[index - 1]
            if name in ("delay", ALL_EDITS):
                expected_time += Decimal(str(args.delay_ms)) * (index - 1) / 1000
            if expected is not None:
                port, length, flags = expected
                if name in ("length", COMBINED_EDIT, ALL_EDITS):
                    length += len(bytes.fromhex(args.append_hex))
                if name in ("tcp-flags", COMBINED_EDIT, ALL_EDITS):
                    flags = 4  # TCP RST bitmask (args.tcp_flags = "R").
                expected = (port, length, flags)
            actual_time = Decimal(row["frame.time_epoch"])
            if vector != expected or abs(actual_time - expected_time) > Decimal("0.000002"):
                raise ValueError(f"Unexpected {name} transformation for source frame {index} in {variant}")
            if vector is None:
                continue
            if by_source.setdefault(index, vector) != vector:
                raise ValueError(f"Duplicate features disagree in {variant}")
        identities = list(by_source)
        changed = list(by_source.values())
        cases[name] = {
            "raw_packets": len(observed),
            "labels": [labels[index - 1] for index in identities] if labels is not None else None,
            "clean_predictions": [clean[index - 1] for index in identities],
            "variant_predictions": model.predict(changed).tolist() if changed else [],
            "feature_changes": sum(features[index - 1] != by_source[index] for index in identities),
        }
    return list(clean.values()), cases


def compare_combined_predictions(cases):
    """Compare the same packet's decision under clean, single, and combined edits."""
    combined = cases[COMBINED_EDIT]
    clean = combined["clean_predictions"]
    padding = cases["length"]["variant_predictions"]
    rst = cases["tcp-flags"]["variant_predictions"]
    if any(cases[name]["clean_predictions"] != clean for name in ("length", "tcp-flags")):
        raise ValueError("The single and combined edits must compare the same clean predictions")
    comparison = {
        "different_from_padding_only": 0,
        "different_from_rst_only": 0,
        "changed_only_when_combined": 0,
        "reverted_to_clean_when_combined": 0,
    }
    for original, pad, reset, both in zip(
        clean, padding, rst, combined["variant_predictions"], strict=True
    ):
        comparison["different_from_padding_only"] += both != pad
        comparison["different_from_rst_only"] += both != reset
        comparison["changed_only_when_combined"] += pad == reset == original and both != original
        comparison["reverted_to_clean_when_combined"] += both == original and (
            pad != original or reset != original
        )
    return comparison


def summarize_unlabeled(path, model, args):
    """Measure prediction sensitivity on an author trace without assuming labels."""
    rows = read_packets(path, args.tshark)
    features = [feature_vector(row) for row in rows]
    times = [Decimal(row["frame.time_epoch"]) for row in rows]
    clean, cases = compare_capture(path, (features, None, None, times), model, args)
    report = {
        "file": path.name,
        "source_sha256": sha256(path),
        "raw_clean_packets": len(rows),
        "complete_clean_rows": len(clean),
        "conditions": {
            name: {
                "raw_packets": case["raw_packets"],
                "unique_packets_scored": len(case["variant_predictions"]),
                "feature_changes": case["feature_changes"],
                "prediction_changes": sum(
                    a != b for a, b in zip(case["clean_predictions"], case["variant_predictions"])
                ),
            }
            for name, case in cases.items()
        },
    }
    if args.include_combined_edit:
        report["conditions"][COMBINED_EDIT]["comparison_to_single_edits"] = (
            compare_combined_predictions(cases)
        )
    return report


def run(args):
    selected_capture = getattr(args, "test_capture", None)
    test_captures = (selected_capture,) if selected_capture else TEST
    captures = {
        scenario: load_labeled_capture(args.data_dir / f"{scenario}.pcap", args.tshark)
        for scenario in (*TRAIN, *test_captures)
    }
    source_hashes = [captures[scenario][2]["source_capture_sha256"] for scenario in (*TRAIN, *test_captures)]
    if len(set(source_hashes)) != len(source_hashes):
        raise ValueError("The split must use distinct source captures")
    train_features = [row for scenario in TRAIN for row in captures[scenario][0]]
    train_labels = [label for scenario in TRAIN for label in captures[scenario][1]]
    if set(train_labels) != set(CLASSES) or len(train_labels) < 5:
        raise ValueError("The training split needs examples from both classes and at least five rows")
    if args.model == "author-knn":
        model, fitted_rows = fit_released_knn(
            [(args.data_dir / f"{scenario}.pcap", captures[scenario][1]) for scenario in TRAIN],
            args.tshark,
        )
        model_name = "Released trainandtest.py kNN (k=5), new fit"
    elif args.model == "author-random-forest":
        model, fitted_rows = fit_rebuilt_forest(train_features, train_labels)
        model_name = "Random Forest from released DeviceProfileTrain.py, new fit"
    else:
        model = KNeighborsClassifier(n_neighbors=5)
        model.fit(train_features, train_labels)
        model_name = "5-nearest neighbors, unscaled, fit once"

    args.output_dir.mkdir(parents=True, exist_ok=True)
    results = [
        compare_capture(args.data_dir / f"{scenario}.pcap", captures[scenario], model, args)
        for scenario in test_captures
    ]
    labels = [label for scenario in test_captures for label in captures[scenario][1]]
    clean_predictions = [prediction for predictions, _ in results for prediction in predictions]
    report = {
        "design": {
            "model": model_name,
            "features": list(FEATURES),
            "flag_encoding": "TCP bitmask parsed from hex",
            "train_captures": list(TRAIN),
            "test_captures": list(test_captures),
            "scikit_learn": sklearn_version,
            "delay_ms_per_gap": args.delay_ms,
            "appended_hex": args.append_hex,
            "drop_or_duplicate_every": args.every,
            "replacement_tcp_flags": args.tcp_flags,
        },
        "inputs": {
            scenario: {
                "source_sha256": manifest["source_capture_sha256"],
                "excerpt_sha256": manifest["pcap_sha256"],
                "label_basis": manifest["label_basis"],
                "class_counts": dict(Counter(labels)),
                "matched_flows": len({
                    entry["flow_uid"] for entry in manifest["labels"] if entry["flow_uid"]
                }),
            }
            for scenario, (_, labels, manifest, _) in captures.items()
        },
        "clean": scores(labels, clean_predictions),
        "clean_by_capture": {
            scenario: scores(captures[scenario][1], predictions)
            for scenario, (predictions, _) in zip(test_captures, results)
        },
        "conditions": {},
    }
    if args.model != "knn":
        report["design"].update(
            flag_encoding="Six released TCP flag codes, distinct numeric codes for other flags",
            split_seed=SEED,
            training_rows_before_split=len(train_features),
            fitted_rows=fitted_rows,
        )
    for name in results[0][1]:
        cases = [case_set[name] for _, case_set in results]
        truth = [label for case in cases for label in case["labels"]]
        before = [prediction for case in cases for prediction in case["clean_predictions"]]
        after = [prediction for case in cases for prediction in case["variant_predictions"]]
        report["conditions"][name] = {
            "raw_packets": sum(case["raw_packets"] for case in cases),
            "unique_packets_scored": len(truth),
            "feature_changes": sum(case["feature_changes"] for case in cases),
            "prediction_changes": sum(a != b for a, b in zip(before, after)),
            "paired_clean": scores(truth, before),
            "disturbed": scores(truth, after),
        }
    if args.include_combined_edit:
        comparisons = [compare_combined_predictions(case_set) for _, case_set in results]
        report["conditions"][COMBINED_EDIT]["comparison_to_single_edits"] = {
            key: sum(comparison[key] for comparison in comparisons) for key in comparisons[0]
        }
    if args.unlabeled_capture:
        report["unlabeled_reference"] = summarize_unlabeled(args.unlabeled_capture, model, args)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DATA)
    parser.add_argument("--model", choices=("knn", "author-knn", "author-random-forest"),
                        default="knn", help="packet classifier to fit once per run")
    parser.add_argument("--tshark", default="tshark")
    parser.add_argument("--unlabeled-capture", type=Path,
                        help="also compare predictions on an original capture without accuracy metrics")
    parser.add_argument("--test", choices=(*DISTURBANCES, "all", ALL_EDITS), default="all",
                        help="run one traffic edit, or all five (default)")
    parser.add_argument("--delay-ms", type=float, default=100.0,
                        help="extra milliseconds per packet gap (default: 100)")
    parser.add_argument("--test-capture", choices=TEST,
                        help="evaluate one held-out capture instead of both")
    parser.add_argument("--include-combined-all", action="store_true",
                        help="also apply all five traffic edits to the same copy")
    parser.add_argument("--include-combined-edit", action="store_true",
                        help="also test one-byte padding and TCP reset on the same packets")
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    if not math.isfinite(args.delay_ms) or args.delay_ms <= 0:
        parser.error("--delay-ms must be a positive finite number")
    if (args.include_combined_edit or args.include_combined_all) and args.test != "all":
        parser.error("combined include options require --test all")
    args.append_hex, args.every, args.tcp_flags = "00", 10, "R"
    if args.output_dir.resolve() == args.data_dir.resolve():
        parser.error("Choose an output directory separate from the input data")
    if args.unlabeled_capture and args.unlabeled_capture.stem in TEST:
        parser.error("Choose an unlabeled capture with a filename distinct from the held-out excerpts")
    output = args.output_dir / "results.json"
    if output.exists() and not args.overwrite:
        parser.error("Choose a fresh output directory or pass --overwrite")
    report = run(args)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.test == "all":
        print(f"Clean held-out results: {report['clean']}")
    else:
        print(f"Model: {report['design']['model']}")
    for name, result in report["conditions"].items():
        print(f"{name}: {result['prediction_changes']} prediction changes over "
              f"{result['unique_packets_scored']} paired packets")
        for label, metrics in (("Original", result["paired_clean"]),
                               ("Edited", result["disturbed"])):
            print(f"  {label}: caught {metrics['tp']} of {metrics['tp'] + metrics['fn']} "
                  f"malicious packets; missed {metrics['fn']}; false alarms {metrics['fp']}")
    if args.unlabeled_capture:
        reference = report["unlabeled_reference"]
        print(f"Unlabeled reference: {reference['file']} "
              f"({reference['complete_clean_rows']} complete rows; no accuracy scores)")
        for name, result in reference["conditions"].items():
            print(f"{name}: {result['prediction_changes']} prediction changes over "
                  f"{result['unique_packets_scored']} paired packets")
    print(f"Report: {output}")


if __name__ == "__main__":
    main()
