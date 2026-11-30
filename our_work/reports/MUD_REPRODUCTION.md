# Reproducibility check on the paper's MUD dataset

November 30, 2026. We selected **MUD**, an original benchmark named in
[IoT-AD Table III and Section V-A](https://arxiv.org/html/2306.06764v1#S5).
This is a small labeled anomaly experiment using the authors' released kNN
trainer. It is separate from the earlier IoT-23 traffic-edit study and the
98.53% device-identification check on the authors' own testbed profiles.

**Result on the separate 800-packet test: 400 attack requests caught, zero
missed, zero false alarms on 400 normal packets; accuracy/recall/F1 100%.**
This is a restricted two-device TCP SYN sample, not a recreation of the complete
published benchmark or a claim that we matched its exact reported score.

## Where the labels come from

The [UNSW MUD publisher](https://iotanalytics.unsw.edu.au/attack-data.html)
provides benign and mixed attack/benign recordings, attack intervals, and
attacker/device metadata. The compact data and original metadata needed to
repeat or inspect our run are included in [data/mud](../data/mud).

- `attackinfo.xlsx`, cells `Attacks!A3:E4`, identifies the WEMO Power Switch
  (MAC `ec:1a:59:79:f4:89`, IP `192.168.1.223`) and Samsung Camera
  (MAC `00:16:6c:ab:6b:88`, IP `192.168.1.248`).
- `Experiments!A29:K31` identifies the local TCP SYN attacker, `192.168.1.205`.
- The six source CSV annotation rows are recorded in `manifest.json`, with
  filenames, line numbers, start/end epoch timestamps and attack rates.
- Class **0** requires a matching annotation interval, destination device MAC/IP,
  the attacker source IP, SYN-only flags, and the annotated destination port
  (49153 for WEMO, 49152 for the camera). We do not label unrelated packets in
  the same time window as attacks. Responses are excluded from this sample.
- Class **1** comes from files published in the benign directory, with the
  selected device MAC/IP and complete TCP inputs. Exactly one selected device
  must match. Labels are assigned before fitting and never from predictions.

The device/attacker workbook was checked directly. Its misdecoded date cells
are not used for timing; the annotation epoch timestamps are authoritative.
These are our packet-level joins to publisher annotations, not the authors'
unreleased prepared IoT-AD table. Metadata and annotation hashes are preserved.

## Sample and evaluation boundary

| Part | Normal data | Attack data | Count |
| --- | --- | --- | --- |
| Training pool | May 28 benign recording, first 200 eligible packets per device | June 1, first 100 requests per device from each 1 and 10 packets/s episode | 800 |
| External test | May 29 benign recording, first 200 eligible packets per device | June 1, first 200 requests per device from the 100 packets/s episode | 800 |

The caps and device/attack selection were fixed before fitting, not selected
for accuracy. Benign days and attack episodes are disjoint. Original source
frame IDs confirm no packet is shared across training and external testing.
The original trainer uses a seeded 75/25 split of the training pool: 600 fitted
rows and 200 internal holdout rows. **The external 800 rows never enter fitting.**

We use the released three inputs: first TCP port (misnamed `DestinationPort`),
frame length, and TCP flags. We reuse the existing consistent flag-code adapter:
its six published categorical codes are preserved and other masks receive
consistent numeric codes. This preprocessing choice is declared; it is not a
recovered encoding table from the original experiment. No classifier source is
edited and no new anomaly detector is introduced. NumPy seed: 8; kNN default k=5.

## Measured results and checks

| External-test outcome | Count |
| --- | --- |
| True positives: annotated attack requests caught | 400 |
| False negatives: annotated attack requests missed | 0 |
| False positives: normal packets flagged | 0 |
| True negatives: normal packets accepted | 400 |

Accuracy, attack recall, attack precision and attack F1 are 100% on this sample;
false-positive rate is 0%. Each device contributes 200 normal and 200 attack test
packets. k=1, 3, 5, 7 and 9 all scored 100% on this same external test; we did not
choose k from these outcomes. The original training script's console output is
its separate internal holdout result and incorrectly says “Decision Tree”.
The fitted estimator used here is its actual kNN, not a Decision Tree or forest.

The 400 attack test rows contain **only two distinct feature signatures**. Both
occur in fitting. Across both classes, 567/800 external rows have a signature
present in the fit. Different attack rates do not change these three packet
features. A perfect result here does not show resistance to unseen attacks.
This balanced first-request sample is not all traffic in the attack windows.

Prepared rows are traceable to original capture names and source frame numbers.
The selected PCAPs let a reviewer inspect the packets without downloading the
full recordings. Source/label joins, packet fields, hashes, repeated runs,
confusion counts and original-file preservation are checked in the dated
[verification record](../verification/mud/mud-replication-verification-2026-11-30.json).
Human review of this new AI-assisted work is still required and is not invented.

## Comparison with the paper

[Figure 7](https://arxiv.org/html/2306.06764v1#S5.F7) shows MUD kNN accuracy at
approximately **91%** (read from the figure). Our **100%** is a narrower
reconstruction: two devices, one incoming attack-request type, capped samples,
a new day/episode split, and the released packet-level features. The paper
covers a broader dataset and describes event signatures as well. Its exact
prepared table, class assembly and evaluation assignment are not recovered.

The verified conclusion is: **the released kNN can separate the selected
publisher-annotated SYN attack requests from the selected normal traffic on an
original paper benchmark.** We have completed a scoped reproducibility check,
including parameter sensitivity and a documented comparison. We have not
replicated the exact 91% benchmark, established an improvement, reproduced all
attack families, or verified interaction rollback. Present that scope plainly.

## One-command rerun from the included data

From the repository root, with the existing dependencies installed:

```bash
source .venv-presentation/bin/activate
python -m our_work.scripts.reproduce_mud
```

This uses the included train/test CSVs and verifies their manifest hashes.
It requires no dataset download or TShark execution for fitting/evaluation.
The unchanged author script, generated model, internal log, external results,
and packet predictions are kept in the ignored directory
`our_work/outputs/pcap_extraction/mud/run/`. The model filename still contains
`MonIoT` because the author script hardcodes it; the input here is MUD.

## Rebuild the sample from raw publisher recordings

Raw recording URLs and SHA-256 hashes are recorded in `data/mud/manifest.json`.
The mixed June 1 recording is complete (2,874,852,804 bytes). For benign May 28
and May 29, we downloaded bytes `0-67108863` with HTTP 206 range responses.
They are PCAPNG despite `.pcap` filenames. Separate extraction copies discard
only incomplete final blocks; the original range downloads remain unchanged.

After obtaining the raw files under the existing ignored directory
`our_work/outputs/pcap_extraction/mud/raw/`, run:

```bash
python -m our_work.scripts.prepare_mud --tshark /opt/homebrew/bin/tshark
python -m our_work.scripts.reproduce_mud
```

Raw input names are `18-06-01.pcap`, `18-05-28.prefix.pcap`,
`18-05-29.prefix.pcap`, `annotations.zip`, and `attackinfo.xlsx`.
No dependency file was added or changed. Publisher license: MIT-0.
Only compact samples/metadata/evidence are included for Git review; multi-GB
raw downloads and generated model output remain ignored. Nothing is committed
or pushed without the user's instruction.
