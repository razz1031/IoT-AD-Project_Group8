"""Count correct predictions, missed attacks, and false alarms."""

from sklearn.metrics import confusion_matrix, f1_score

CLASSES = ("benign", "malicious")


def scores(labels, predictions):
    """Return the same binary metrics for MUD and the traffic-edit study."""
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
