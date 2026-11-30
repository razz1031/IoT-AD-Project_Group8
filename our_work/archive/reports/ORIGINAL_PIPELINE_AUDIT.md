# Original IoT-AD pipeline audit

Source inspection first recorded November 1, 2026. The November 7 update
explains how we worked around the missing files without changing the authors'
code.

## Findings

The [authors' public repository](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector)
contains Python scripts and PCAP captures. The release we inspected did not
include the prepared `pptp.csv` or the fitted model expected by its validation
script. The adapted notebook later produced an extraction CSV; it is not the
missing labeled training table.

| Source | What it expects or produces |
| --- | --- |
| `original/trainandtest.py` | Reads `pptp.csv`; selects `DestinationPort`, `Length`, `FlagValue`; fits kNN; active save path is `KNeighbor_profilesMonIoT.pkl` |
| `original/validation.py` | Reads `pptp.csv` and the same three features, but loads `RandomForest_profilespingpong.pkl` |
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

## How we worked around it

We kept the three fields and nearest-neighbor algorithm from the released
training script and trained a new model on [documented IoT-23 labels](../../data/iot23/README.md).
We used the same fit for every clean and edited test capture. We did not use a
capture name or a Scapy edit as a label.

The [final report](../../reports/FINAL_REPORT.md) shows labeled IoT-23 results and a separate
prediction-only check on the authors' `10action1.pcap`. The older Govee tool
simply checks that known edits differ from one reference. Neither path runs
the authors' original fitted model or tests live device recovery.

## Follow-up with compatible inputs

**November 30 supplied-data follow-up:** We also ran the unchanged kNN trainer
on the three supplied profiles and IP filters named by `DeviceProfileTrain.py`.
Following its manual labeling step, IDs 1/2/3 identify the source devices.
The run scored 670/680 (98.53%) device predictions. A generated validation copy
changes only the hardcoded model filename and matches the saved kNN on all
2,717 rows. This establishes a working supplied-data classification path; it
does not recover anomaly/event ground truth or verify Figure 7's anomaly score.
See [the reproducible run and comparison](ORIGINAL_TESTBED_REPRODUCTION.md).

We supplied a temporary `pptp.csv` built from our labeled training captures
and ran the authors’ unmodified kNN trainer. We also trained a Random Forest
using the model family from `DeviceProfileTrain.py`. When given that newly
fitted forest under the expected filename and a compatible CSV, the original
validator matched our paired runner on both the clean and RST test inputs.
[Follow-up results](../../reports/FINAL_REPORT.md#follow-up-with-the-authors-scripts)

## Recheck commands

Run from the project root:

```bash
rg --files original our_work | rg '\.(csv|pkl|pickle|joblib)$'
rg -n "read_csv|pickle.load|pickle.dump|KNeighborsClassifier|RandomForestClassifier" \
  original/preprocess.py original/DeviceProfileTrain.py \
  original/trainandtest.py original/validation.py
```

Look for the exact required author filenames in the first command's output.
The second command shows the input and model mismatch. Keep any future
portability fixes in `our_work/`; leave `original/` unchanged.

## If the team wants the authors' trained detector

Recover a documented, labeled training CSV and the matching trained model from
the authors or an instructor-provided source. Confirm that the model expects the
same feature names and order produced from the PCAPs. If these artifacts cannot
be recovered, ask the team/instructor whether the documented adaptation meets the assignment. Describe it as a new fit
using the released inputs and algorithm.
