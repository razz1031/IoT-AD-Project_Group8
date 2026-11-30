"""Train the authors' kNN on the included MUD sample and check its predictions."""

import argparse
from collections import Counter
import contextlib
import csv
import json
import os
from pathlib import Path
import runpy
import sys

import numpy as np
import pandas as pd
from sklearn import __version__ as sklearn_version
from sklearn.neighbors import KNeighborsClassifier

from .author_models import flag_code
from .evaluation import scores
from .pcap_modifier import sha256

ROOT = Path(__file__).resolve().parents[2]
TRAINER = ROOT / "original/trainandtest.py"
COLUMNS = [
    "Time", "SourceIP", "DestinationIP", "Length",
    "DestinationPort", "FlagValue", "Label",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "our_work/data/mud")
    parser.add_argument(
        "--output-dir", type=Path,
        default=ROOT / "our_work/outputs/pcap_extraction/mud/run",
    )
    args = parser.parse_args()
    data_folder = args.data_dir.resolve()
    output_folder = args.output_dir.resolve()
    output_folder.mkdir(parents=True, exist_ok=True)

    # Read the two separate tables and check them before training.
    manifest = json.loads((data_folder / "manifest.json").read_text())
    training = read_table(data_folder / "train.csv")
    testing = read_table(data_folder / "test.csv")
    check_data(data_folder, manifest, training, testing)

    # Give the authors' script the filename and columns it expects.
    write_training_table(training, output_folder / "pptp.csv")
    author_run = train_original_model(output_folder)

    # Evaluate packets that were kept out of the training table.
    report, predictions = evaluate(author_run, training, testing, data_folder)
    save_results(output_folder, report, testing, predictions)
    print_summary(report, output_folder)


def read_table(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def check_data(folder, manifest, training, testing):
    """Check the file hashes, class counts and separation of source packets."""
    for filename, expected_hash in manifest["files_sha256"].items():
        if sha256(folder / filename) != expected_hash:
            raise ValueError(f"Data file differs from the manifest: {filename}")

    for name, rows in [("training", training), ("test", testing)]:
        counts = Counter(int(row["Label"]) for row in rows)
        if counts != {0: 400, 1: 400}:
            raise ValueError(f"Unexpected class counts in the {name} table: {counts}")

    training_ids = {(row["SourceCapture"], row["SourceFrame"]) for row in training}
    testing_ids = {(row["SourceCapture"], row["SourceFrame"]) for row in testing}
    if len(training_ids) != len(training) or len(testing_ids) != len(testing):
        raise ValueError("A table contains repeated source packets")
    if training_ids & testing_ids:
        raise ValueError("The training and test tables share source packets")


def write_training_table(training, path):
    """Create pptp.csv for the unchanged author trainer."""
    with path.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(COLUMNS)
        for row in training:
            values = []
            for column in COLUMNS:
                value = row[column]
                if column == "FlagValue":
                    value = flag_code(int(value, 16))
                values.append(value)
            writer.writerow(values)


def train_original_model(output_folder):
    """Run the original script and keep its files and console log together."""
    os.environ.update(
        MPLBACKEND="Agg", MPLCONFIGDIR=str(output_folder / "matplotlib"),
    )
    previous_folder = Path.cwd()
    try:
        os.chdir(output_folder)
        np.random.seed(8)
        with (output_folder / "original-trainer.log").open("w") as stream:
            with contextlib.redirect_stdout(stream):
                return runpy.run_path(str(TRAINER), run_name="__main__")
    finally:
        os.chdir(previous_folder)


def label_names(values):
    """Our prepared tables use 0 for attack requests and 1 for normal traffic."""
    names = {0: "malicious", 1: "benign"}
    return [names[int(value)] for value in values]


def evaluate(author_run, training, testing, data_folder):
    model = author_run["clf"]
    if set(model.classes_) != {0, 1}:
        raise ValueError("The fitted model must contain both classes")

    vectors = []
    for row in testing:
        port = int(row["DestinationPort"])
        length = int(row["Length"])
        flags = flag_code(int(row["FlagValue"], 16))
        vectors.append((port, length, flags))
    features = pd.DataFrame(vectors, columns=author_run["X"].columns)
    truth = [int(row["Label"]) for row in testing]
    predictions = list(map(int, model.predict(features)))
    actual_labels = label_names(truth)
    predicted_labels = label_names(predictions)

    measured = scores(actual_labels, predicted_labels)
    positive_predictions = measured["tp"] + measured["fp"]
    measured["malicious_precision"] = (
        measured["tp"] / positive_predictions if positive_predictions else 0.0
    )

    # Change only k to check sensitivity. The reported default remains k=5.
    sensitivity = {}
    for k in (1, 3, 5, 7, 9):
        candidate = KNeighborsClassifier(n_neighbors=k)
        candidate.fit(author_run["X_train"], author_run["y_train"])
        candidate_predictions = candidate.predict(features)
        sensitivity[str(k)] = scores(actual_labels, label_names(candidate_predictions))

    per_device = {}
    for name in sorted({row["Device"] for row in testing}):
        positions = [i for i, row in enumerate(testing) if row["Device"] == name]
        per_device[name] = scores(
            [actual_labels[i] for i in positions],
            [predicted_labels[i] for i in positions],
        )

    training_signatures = {tuple(row) for row in author_run["X_train"].to_numpy()}
    repeated_test_rows = sum(tuple(row) in training_signatures for row in vectors)
    attack_signatures = {vector for vector, label in zip(vectors, truth) if label == 0}

    # Keep detailed checks in the report rather than crowding the terminal.
    report = {
        "task": "MUD scoped TCP SYN anomaly replication; not the complete published benchmark",
        "model": "Unchanged original/trainandtest.py kNN k=5, newly fitted",
        "seed": 8,
        "learned_classes": list(map(int, model.classes_)),
        "estimator_parameters": model.get_params(),
        "python_version": sys.version.split()[0],
        "sklearn_version": sklearn_version,
        "trainer_sha256": sha256(TRAINER),
        "manifest_sha256": sha256(data_folder / "manifest.json"),
        "prepared_training_rows": len(training),
        "fitted_rows": len(author_run["X_train"]),
        "internal_holdout_rows": len(author_run["X_test"]),
        "external_test_rows": len(testing),
        "external_test": measured,
        "internal_holdout_accuracy": float(
            model.score(author_run["X_test"], author_run["y_test"])
        ),
        "source_packet_overlap": 0,
        "k_sweep_same_fit_split": sensitivity,
        "test_rows_with_signature_seen_in_fit": repeated_test_rows,
        "unique_attack_test_signatures": len(attack_signatures),
        "by_device": per_device,
        "limitations": [
            "Two devices; incoming local SYN requests only",
            "New capped episode/day split, not recovered original table/split",
            "Test request signatures also occur in fitting; not unseen-attack generalization",
            "Three released packet features; no event/controller/rollback reproduction",
        ],
        "class_ids": {"anomaly": 0, "benign": 1},
        "paper_comparison": "Figure 7 MUD kNN about 91%; not directly equivalent in scope/split",
    }
    return report, predictions


def save_results(folder, report, testing, predictions):
    (folder / "results.json").write_text(json.dumps(report, indent=2) + "\n")
    with (folder / "test-predictions.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["source_capture", "source_frame", "truth", "prediction"])
        for row, prediction in zip(testing, predictions):
            writer.writerow([
                row["SourceCapture"], row["SourceFrame"], row["Label"], prediction,
            ])


def print_summary(report, folder):
    result = report["external_test"]
    print("MUD test results")
    print(f"Training packets used: {report['fitted_rows']}")
    print(f"Test packets: {result['packets']}")
    print(f"Attack packets caught: {result['tp']} / {result['tp'] + result['fn']}")
    print(f"Attack packets missed: {result['fn']}")
    print(f"Normal packets accepted: {result['tn']} / {result['tn'] + result['fp']}")
    print(f"False alarms: {result['fp']}")
    print(f"Accuracy: {result['accuracy']:.2%}")
    print("Scope: two devices and TCP SYN requests.")
    print(f"Saved results: {folder / 'results.json'}")


if __name__ == "__main__":
    main()
