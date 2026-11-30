# Running the authors' code on their supplied testbed recordings

This earlier device-only investigation is archived. The active labeled benchmark
is described in [MUD_REPRODUCTION.md](../../reports/MUD_REPRODUCTION.md).

November 30, 2026. This run uses only the authors' supplied PCAP files and
executes their unchanged `original/trainandtest.py`. No external dataset is used.

**Observed result: 670 of 680 test packets correctly assigned to their device
profile (98.53%).** This reproduces a working released-script classification
experiment. It does not verify the paper's published anomaly-detection accuracy.

## Data and preparation

We selected the three recordings explicitly referenced by
`original/DeviceProfileTrain.py`, using its own device-IP filters:

| Supplied profile | Device IP | Assigned device ID | Filtered packets | Complete TCP rows |
| --- | --- | --- | --- | --- |
| `PlugTkn.pcap` | 192.168.1.4 | 1 | 171 | 169 |
| `PlugWM.pcap` | 192.168.1.5 | 2 | 2,019 | 1,959 |
| `bulb1.pcap` | 192.168.1.26 | 3 | 589 | 589 |

Files are in `original/Dataset/Profile trace/`. The authors' profile trainer
asks users to supply a device name and numeric label. We made that manual step
explicit: IDs 1, 2 and 3 identify the three source profiles. These are newly
assigned **device IDs**, not independently verified normal/anomalous labels and
not a recovered copy of the paper's original label assignments. No packet was
labeled anomalous from its filename or from a traffic modification.

TShark extracts the same six fields used by the authors: time, source IP,
destination IP, frame length, first TCP port, and TCP flags. We use an argument
list and `-Y` to apply the original IP predicates without their shell quoting
problem. The combined `pptp.csv` has 2,779 rows; the unchanged trainer drops
62 incomplete rows. Its selected inputs are `DestinationPort`, `Length` and
`FlagValue`. Despite that column name, `tcp.port` supplies the first TCP port,
normally the source port. Time and IP addresses are not classifier inputs.

The original encoder and kNN are preserved. We set NumPy seed 8 and
`PYTHONHASHSEED=0` for repeatability; these are not recovered paper parameters.
The original 75/25 random packet split fits 2,037 rows and tests 680. No source
packet appears on both sides, but 165 TCP flows span both sides and 508 test
feature vectors also occur in training. This is not a held-out recording/flow test.

## Measured output

The actual saved estimator is `KNeighborsClassifier`, k=5, with default parameters.
The original console text calls it a “Decision Tree”; that text is mislabeled.

| Actual profile | Predicted PlugTkn | Predicted PlugWM | Predicted bulb1 |
| --- | --- | --- | --- |
| PlugTkn | 42 | 0 | 0 |
| PlugWM | 0 | 496 | 3 |
| bulb1 | 1 | 6 | 132 |

Ten predictions were wrong. Always choosing the largest test class would score
73.38%. The same split scored 98.38%, 98.53%, 98.53%, 98.82%, and 98.97% for
k=1, 3, 5, 7, and 9. These are sensitivity checks, not a separate tuning/test
procedure; k=5 remains the reported authors' default.

The trainer saves `KNeighbor_profilesMonIoT.pkl`, although `validation.py` expects
`RandomForest_profilespingpong.pkl`. Our runner generates a validation copy that
changes **only that filename expression** to the actual kNN artifact. It does not
turn kNN into Random Forest. All 2,717 validation predictions matched the saved
model's predictions. All files under `original/` retain their original hashes.

## Comparison with the paper

The [paper's Table III and Section V-A](https://arxiv.org/html/2306.06764v1#S5)
identify the authors' own smart-home testbed as an evaluation dataset and link
the supplied repository. We used three released profiles from that dataset,
not the complete 12-device, ten-day experiment.

[Figure 7](https://arxiv.org/html/2306.06764v1#S5.F7) plots testbed kNN anomaly
identification at approximately 92% (read from the figure). Our 98.53% is a
three-device identity score using newly assigned device IDs. The target labels,
sample and split differ, so subtracting these scores would not measure a valid
reproduction error. The paper's overall “up to 98%” claim is not a verified
match merely because our number is close.

**Status:** the released classifier and its validation path work on supplied
author recordings. The published anomaly result remains unverified: this run
does not recover the paper's anomaly/event labels, original prepared table, or
evaluation split. A verified accuracy result requires matching those definitions;
we have not manufactured them. Human review of this new run remains pending.

## Repeat the run

### Follow-up: what prevents anomaly-score verification

We checked both upstream branches and all 19 reachable commits (47 unique file
paths), plus the releases listing. No standalone prepared CSV/label table or
saved classifier was present in those paths. The `dataset` branch contains code,
not extra labeled recordings. This is a check of public release contents, not a
claim that the authors never created the artifacts. See the
[dated release check](../../verification/source/author-label-release-check-2026-11-30.json).

The authors' source defines class 0 as “anomaly”, but our three-profile fit has
only classes 1, 2 and 3. A closed-set kNN can return only a learned class; this
fit has no confidence/distance rejection rule that produces class 0.

The supplied `anomaly.pcap` has 46,637 frames, of which 23,092 have complete TCP
inputs. Using the frozen training flag encoding, all 23,092 were scored:
4,105 as profile 1, 14,624 as profile 2, and 4,363 as profile 3. None was assigned
class 0. There are also 38 frames involving one of the selected device IPs.
That observation does not establish their true normal/anomalous status. Neither
the capture name nor an IP match supplies independent anomaly ground truth.

These are **prediction counts, not detection accuracy, recall or false alarms**.
They do not establish failure of the authors' published fitted model, which we
do not possess. They show why the current reconstructed device-only fit cannot
verify its anomaly score. The original device result remains 670/680 (98.53%).
[Probe results](../../verification/testbed/author-anomaly-probe-2026-11-30.json) ·
[execution log](../../verification/testbed/author-anomaly-probe-2026-11-30.log).

The numerical reproduction cannot be completed from these released inputs
alone. It needs the chosen experiment's labeled table (including class 0), or
equivalent trustworthy event/packet annotations, and the evaluation definition.
A generated replacement model or invented anomaly labels would not recover
that evidence. This report documents a partial/unsuccessful verification of the
published anomaly metric; it does not mark that metric reproduced.

To repeat the diagnostic alongside the unchanged baseline:

```bash
python -m our_work.archive.scripts.reproduce_author_testbed --probe-anomaly \
  --output-dir our_work/outputs/pcap_extraction/author-testbed-probe
```

### Device-profile baseline

From the repository root:

```bash
source .venv-presentation/bin/activate
python -m our_work.archive.scripts.reproduce_author_testbed --tshark /opt/homebrew/bin/tshark
```

No dependency changes are needed. Generated CSV, fitted model, validation copy,
logs, results JSON and packet predictions are written to the already ignored
`our_work/outputs/pcap_extraction/author-testbed/`. The original files and earlier
IoT-23 experiment are not overwritten. Nothing was committed or pushed.

The [dated result](../../verification/testbed/author-testbed-results-2026-11-30.json),
[original trainer output](../../verification/testbed/author-testbed-trainer-2026-11-30.log),
and [verification record](../../verification/testbed/author-testbed-verification-2026-11-30.json)
preserve the measured result. A repeat run matched the test predictions and
scientific result exactly. All 11 existing unit tests passed; those tests do not
establish the paper's accuracy claim.
