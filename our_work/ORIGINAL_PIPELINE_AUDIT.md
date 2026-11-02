# Original IoT-AD pipeline audit

Checked November 1, 2026. This is a source and artifact inspection, not a claim
that the authors' detector was executed.

## Findings

The [authors' public repository](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector)
contains Python scripts and PCAP captures, but its current `main` tree does not
provide the prepared `pptp.csv` or trained `.pkl` model expected by the local
training and validation scripts. A local search of `original/` and `our_work/`
also found no `.csv`, `.pkl`, `.pickle`, or `.joblib` artifacts.

| Source | What it expects or produces |
| --- | --- |
| `original/trainandtest.py` | Reads `pptp.csv`; selects `DestinationPort`, `Length`, `FlagValue`; fits kNN; active save path is `KNeighbor_profilesMonIoT.pkl` |
| `original/validation.py` | Reads `pptp.csv` and the same three features, but loads `RandomForest_profiles_pingpong.pkl` |
| `original/DeviceProfileTrain.py` | Uses interactive file selection and manual device/number labels; saves `RandomForest{i}_profile.pkl` |
| `original/preprocess.py` | Calls TShark on a relative PCAP path, then opens a hardcoded Windows CSV path |

The local `original/Dataset/Profile trace/anomaly.pcap` is present, but no
annotation file or source documentation explains its packet labels. Its filename
alone is not enough to use it as verified attack ground truth. The other profile
captures also have no per-packet label sidecar.

The paper describes packet-event signatures and reports evaluation on MUD,
Mon(IoT)r, PingPong, and an authors' testbed. It does not document the local
`anomaly.pcap` filename as a labeled attack trace. See the accepted
[paper](https://arxiv.org/html/2306.06764), especially Sections IV-B and V-A.

## What this means for our demo

The exact published training/validation run cannot be reproduced from the
available repository files: its prepared CSV and matching model are absent, and
its active training and validation model paths disagree. Do not create labels
from packet edits or call a model trained from guessed labels the authors'
detector.

The current one-command demo remains a separate, reproducible reference-signature
prototype. It generates five controlled PCAP variants and checks whether their
known edits differ from one clean reference. This supports a software
demonstration of controlled traffic-change detection, but does not establish the
published detector's accuracy, false-alarm rate, or response to attacks.

## Recheck commands

Run from the project root:

```bash
rg --files original our_work | rg '\.(csv|pkl|pickle|joblib)$'
rg -n "read_csv|pickle.load|pickle.dump|KNeighborsClassifier|RandomForestClassifier" \
  original/preprocess.py original/DeviceProfileTrain.py \
  original/trainandtest.py original/validation.py
```

The first command currently returns no matching data/model artifact. The second
shows the input and saved-model mismatch described above. Keep any future
portability fixes in `our_work/`; leave `original/` unchanged.

## If the team wants the authors' trained detector

Recover a documented, labeled training CSV and the matching trained model from
the authors or an instructor-provided source. Confirm that the model expects the
same feature names and order produced from the PCAPs. If these artifacts cannot
be recovered, ask the team/instructor whether the current clearly labeled
prototype is an acceptable adjusted demo before presenting it as the
original-detector experiment.
