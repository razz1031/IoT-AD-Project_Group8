# What happened when we changed the network traffic?

Group 8 · CS 4371 Computer System Security · Fall 2026

We tested how a fixed detector responds to edits in recorded IoT traffic. We
compared clean packets with five individual edits and a sixth condition applying
all five edits to the same recording. We also retained the earlier comparison
that combined padding and TCP reset. Each model classified packets as
benign or malicious using the first TCP port, the full frame length, and the
TCP flags.

[Earlier baseline slides and speaker notes](presentation/Group_8_IoT_AD_Final_Demo.pptx) ·
[Research history](RESEARCH_PROGRESS.md) · [AI verification log](../AI_AUDIT.md)

## What we did

The released trainer expects a labeled file called `pptp.csv` and saves a kNN
model. The validation script expects a fitted Random Forest. Neither required
artifact was in the release we inspected. We adapted the supplied notebook to
recreate the packet extraction and matched all 809 rows from the archived
`10action1.pcap` extraction. In the 557 complete rows, the column called
`DestinationPort` matched the TCP source port because the released converter
takes the first TCP port TShark returns. We used that same field in our models.
[Original pipeline audit](ORIGINAL_PIPELINE_AUDIT.md) ·
[Extraction notebook](pcap_extraction.ipynb)

We fitted our first kNN model on 1,001 labeled packets from Torii 20-1 and Philips
Hue 4-1. We evaluated it on 1,009 packets from two different captures, Torii 21-1
and Somfy 7-3. We carried each packet's existing label into its edited copies.
We compared only the surviving packets in the drop test and scored each source
packet once in the duplication test. The authors' `10action1.pcap` supplied a
separate check of which decisions changed. It had 557 usable packets and no
verified class labels. [Data and labels](data/iot23/README.md)

### Follow-up with the authors’ scripts

We created a temporary `pptp.csv` from the labeled training captures and ran the
authors’ unmodified `trainandtest.py`, which fitted and saved its own kNN model.
We also rebuilt a Random Forest using the released profile code. Both used the
same 750 training rows from a seeded 75% split and kept the six TCP flag codes
from the released scripts, with a consistent fallback for other flags. We kept
each fit fixed across all its tests. These were newly trained packet classifiers
using IoT-23 labels.

When we supplied our rebuilt forest to the authors’ unmodified `validation.py`,
its predictions matched our runner on all 1,009 clean packets and all 1,009 TCP
reset packets. [Validation check](verification/author-validation-check.json) ·
[Run the follow-up](../README.md#run-the-released-code-follow-up)

### How the final study relates to the proposal

Task 2 asked how IoT-AD handles delayed or disturbed traffic. Task 3 proposed
editing recorded PCAP files and comparing original and modified traffic through
the same detection process. We completed that comparison for five individual
edits and one all-five combination, keeping each fitted classifier fixed.

The data and model required an adaptation. The original prepared training CSV,
fitted validation model, and trusted labels for the author recording were
unavailable. We therefore measured accuracy on labeled IoT-23 excerpts using
new fits of the released packet methods. We also measured prediction changes
on the original author recording. This answers the traffic-sensitivity question
for the tested packet classifiers. The paper's original accuracy, complete
framework, and fitted model remain unreproduced.

The proposal's checks included small controlled samples and Wireshark review.
Rojan ran the individual model demonstrations and the 10-test suite, previously
checked the extraction notebook and paired captures in Wireshark, and confirmed
his review of the displayed findings on November 22. Codex ran the new six-test
suites and the current 11-test suite. Rojan's confirmation records review of
those reported outputs. [Verification record](../AI_AUDIT.md#log)

## Task 4 · Demo and evidence

### What we found

On clean traffic, the rebuilt forest caught 499 of the 500 malicious packets.
It also flagged 238 of the 509 benign packets. The table shows why we tracked
false alarms alongside detection.

| Model on 1,009 clean IoT-23 packets | Malicious packets caught | Benign packets flagged | Accuracy |
| --- | ---: | ---: | ---: |
| First kNN fit | 500 / 500 | 349 / 509 | 65.4% |
| kNN trained by the authors’ script | 267 / 500 | 413 / 509 | 36.0% |
| Rebuilt Random Forest | 499 / 500 | 238 / 509 | 76.3% |

All 349 false alarms in the first fit came from Somfy. That fit had a 68.6%
false-alarm rate and a malicious-class F1 score of 0.741. The captures do not
tell us why Somfy was harder to classify. [First run results](verification/paired-study-with-reference.json)

### What each edit showed

The last three columns count predictions that changed on the labeled set.

| Traffic edit | Labeled frames compared | First kNN | kNN trained by the authors’ script | Rebuilt Random Forest |
| --- | ---: | ---: | ---: | ---: |
| Add 100 ms to each gap | 1,009 | 0 | 0 | 0 |
| Append one byte | 1,009 | 0 | 320 | 0 |
| Drop every 10th frame | 909 | 0 | 0 | 0 |
| Repeat every 10th frame | 1,009 | 0 | 0 | 0 |
| Set TCP flags to RST | 1,009 | 0 | 0 | 24 |

### Detection counts for the final six tests

Each count below comes from the saved six-condition reports. The denominator
for malicious packets is 500 in the full set and 450 after dropping. False
alarms are counted among 509 benign packets, or 459 after dropping. Duplicated
frames are scored once per source packet.

**kNN trained by the authors’ script**

| Condition | Malicious caught | Malicious missed | Benign falsely flagged | Accuracy | Predictions changed |
| --- | ---: | ---: | ---: | ---: | ---: |
| 100 ms delay | 267 / 500 | 233 | 413 / 509 | 36.0% | 0 |
| One-byte padding | 500 / 500 | 0 | 500 / 509 | 50.4% | 320 |
| Drop every tenth frame | 239 / 450 | 211 | 373 / 459 | 35.8% | 0 |
| Duplicate every tenth frame | 267 / 500 | 233 | 413 / 509 | 36.0% | 0 |
| TCP flags set to RST | 267 / 500 | 233 | 413 / 509 | 36.0% | 0 |
| All five edits together | 450 / 450 | 0 | 450 / 459 | 50.5% | 288 |

**Rebuilt Random Forest**

| Condition | Malicious caught | Malicious missed | Benign falsely flagged | Accuracy | Predictions changed |
| --- | ---: | ---: | ---: | ---: | ---: |
| 100 ms delay | 499 / 500 | 1 | 238 / 509 | 76.3% | 0 |
| One-byte padding | 499 / 500 | 1 | 238 / 509 | 76.3% | 0 |
| Drop every tenth frame | 449 / 450 | 1 | 212 / 459 | 76.6% | 0 |
| Duplicate every tenth frame | 499 / 500 | 1 | 238 / 509 | 76.3% | 0 |
| TCP flags set to RST | 475 / 500 | 25 | 238 / 509 | 73.9% | 24 |
| All five edits together | 429 / 450 | 21 | 212 / 459 | 74.4% | 20 |

For dropping and the all-five condition, prediction changes are measured
against the clean versions of the same surviving packets. A smaller raw count
of changes can reflect a smaller comparison set.
[Saved kNN report](verification/all-five-author-knn.json) ·
[Saved forest report](verification/all-five-author-random-forest.json)

Padding and reset each changed a model input on all 1,009 labeled frames.
Padding raised accuracy for the kNN trained by the authors’ script from 36.0%
to 50.4%. It caught all 500 malicious packets but also flagged 500 of 509 benign
packets. Reset lowered forest accuracy from 76.3% to 73.9% by causing 24 more
misses. Its false-alarm count stayed at 238.

The delay changed timestamps, which the models do not read. Dropping and
duplicating frames left the surviving packets' inputs intact. The drop test
left 909 labeled packets and 504 usable author packets. On those same 909 labeled
packets, the first fit scored 65.3% both before and after the edit. The 65.4%
score used the full clean set. Duplication added 100 labeled frames to the
capture, giving 1,109 frames and 1,009 source packets to compare.

On the authors’ unlabeled capture, only reset changed predictions. Of the 557
usable packets, it changed 31 decisions in the first kNN fit, 37 in the kNN
trained by the authors’ script, and 51 in the rebuilt forest.
[Released kNN results](verification/author-knn-results.json) ·
[Rebuilt forest results](verification/author-random-forest-results.json)

### What happened when we combined two edits?

We added one byte and set the TCP flags to reset on the same packets. In the
labeled test, kNN matched padding alone for every packet, with 320 decisions
changed from clean traffic. It caught 500 of 500 malicious packets and wrongly
flagged 500 of 509 benign ones. The forest matched reset alone, with 24 decisions
changed. It caught 475 of 500 malicious packets and wrongly flagged 238 of 509
benign ones. On the unlabeled author trace, both models matched reset alone.
This was one pair of edits at the tested settings.

Two Torii 21-1 packets show what the comparison means. Frame 12 went from 60
bytes with ACK to 61 bytes with RST. The kNN switched its decision from benign
to malicious with padding alone and gave the same answer with both edits.
Frame 50 went from 91 bytes with PSH + ACK to 92 bytes with RST. The forest
switched from malicious to benign with reset alone and gave the same answer
with both. Both frames were labeled malicious.

We checked the result by reading the saved captures directly with TShark and
rescoring the packets separately from the paired runner. That confirmed the
same per-packet decisions, including 233 changed kNN predictions in Torii and
87 in Somfy. All 24 forest changes were in Torii.
[Packet audit evidence](verification/combined-edit-packet-audit.json) ·
[Combined kNN results](verification/combined-edit-author-knn.json) ·
[Combined forest results](verification/combined-edit-author-random-forest.json)

### What happened when we combined all five edits?

On November 22 we ran the five edits separately and added a sixth condition
with all five on the same recording. We applied delay, padding, RST, dropping,
then duplication. The five separate conditions matched the saved follow-up
results. The combined condition left 909 distinct source packets, including
450 labeled malicious and 459 benign packets. Duplicating every tenth surviving
frame produced 999 stored frames. We scored each surviving source packet once.

On this same surviving set, the kNN caught 239 of 450 malicious packets before
the edits and 450 afterward. False alarms increased from 373 to 450 of 459
benign packets. In total, 288 paired predictions changed. The forest caught
449 of 450 malicious packets before the edits and 429 afterward. Its false
alarms stayed at 212 of 459 benign packets, and 20 predictions changed.
These counts use the surviving set for both sides of the comparison.

This tests one combination and order at the configured settings. The lower
absolute prediction-change counts than the padding-plus-RST run involve a
smaller packet set after dropping. [Six-condition kNN results](verification/all-five-author-knn.json)
and [forest results](verification/all-five-author-random-forest.json) record
the measurements. A regression check verifies the saved combined capture's
packet lengths, flags, timestamps, duplicates, and original packet IDs.

### Reproduce the results

The final presentation uses the two six-condition reports. From the project
root, these commands regenerate them and print detection counts for each edit:

```bash
.venv-presentation/bin/python -m our_work.scripts.trainandtest \
  --model author-knn --include-combined-all \
  --tshark /opt/homebrew/bin/tshark \
  --output-dir our_work/outputs/presentation-knn --overwrite
.venv-presentation/bin/python -m our_work.scripts.trainandtest \
  --model author-random-forest --include-combined-all \
  --tshark /opt/homebrew/bin/tshark \
  --output-dir our_work/outputs/presentation-forest --overwrite
cmp our_work/outputs/presentation-knn/results.json our_work/verification/all-five-author-knn.json
cmp our_work/outputs/presentation-forest/results.json our_work/verification/all-five-author-random-forest.json
```

These paths use the local presentation environment and Homebrew TShark.
[Portable setup and local webpage instructions](../README.md#run-one-test-or-all-five-combined)
explain installation and single-condition commands. Both generated result JSONs
currently match the saved reports. The current suite contains 11 passing tests.

The earlier first-fit baseline remains reproducible with the following command.

From the repository root, after installing the dependencies and TShark, run
the baseline comparison and check the output against the saved report.
[Setup](../README.md#install-tshark-separately)

```bash
python -m our_work.scripts.trainandtest --output-dir our_work/outputs/paired_study \
  --unlabeled-capture original/Dataset/10action1.pcap
cmp our_work/outputs/paired_study/results.json our_work/verification/paired-study-with-reference.json
python -m unittest discover -s our_work/tests -v
```

Use a fresh output directory or pass `--overwrite`. To run only the labeled
study, omit `--unlabeled-capture` and its filename and compare with
`verification/paired-study-results.json`. The saved baseline matched the rerun
exactly, and the 10 tests available at that stage passed. The separate Govee demo confirmed
that the five edits were visible against one 207-packet reference.
[Labeled-only results](verification/paired-study-results.json) ·
[Run the combined edit](../README.md#test-padding-and-tcp-reset-together)

In Wireshark, compare frame 1 of `our_work/data/iot23/21-1.pcap` with the padded
copy. Its frame length should go from 102 to 103 bytes. The first gap should go
from 4.981 to 104.981 ms in the delay copy. To see the gap, use **View → Time
Display Format → Seconds Since Previous Captured Packet**. For the combined
edit, inspect frames 12 and 50 in `21-1.length-and-tcp-flags.pcap`. TShark
confirmed the field changes, and Rojan Regmi confirmed the combined-edit
Wireshark check on November 7. [AI audit](../AI_AUDIT.md#log)

## Task 5 · What the results mean

The paper evaluates a wider IoT anomaly detection framework with event
signatures that can include timing. Our comparison used packet fields, so the
delay result applies to these fitted classifiers. Padding helped the released
kNN catch more malicious packets at the cost of many more false alarms. Reset
made the forest miss more malicious packets. For a smart-home gateway, both
kinds of errors matter if an alert can lead to a device being isolated.

The work connects to the course's network stack and intrusion-detection topics.
RST changes a TCP transport header, padding changes the packet size seen by the
classifier, and delay, drops, and duplicates change the timing or delivery
pattern. The false alarms show why an alert needs careful interpretation before
a smart-home controller blocks a device. The same comparison can inform packet
filtering at an IoT gateway. We measured recorded-file classification and did
not measure live gateway behavior.

We tested recorded traffic from two labeled captures and one malware family.
Many packets share connections, and the Somfy excerpt has one TCP stream.
The results describe these captures and settings. The experiment did not cover
live traffic, retransmissions, or device recovery.

## Task 6 · What went wrong

The AI first suggested building a separate timing detector. The user checked
the proposal and pointed out that the question was how a fixed detector
responds when the traffic changes. That kept the experiment focused on the
clean-versus-edited comparison. [Audit entry #2](../AI_AUDIT.md#log)

The first padding code appended a byte but left the frame length stored in
the saved capture unchanged. TShark revealed that the detector still read the
old length. After the fix, it saw the extra byte on all 1,009 labeled frames.
A test now checks the frame length after saving and reopening a capture.
[Audit entry #12](../AI_AUDIT.md#log)

## Completion and verification

The implemented traffic-sensitivity study and this report are complete for the
adapted scope described above. Rojan Regmi confirmed his review of the reported
findings and local presentation results on November 22, 2026. The new all-five
runs and 11-test checks were executed by Codex. The audit records which checks
Rojan ran himself and which reported outputs he reviewed. He subsequently
confirmed that he had read the updated report and documentation, completing
his final wording review. The later 12 independent condition reruns were
executed by Codex and matched the archived results. Another teammate's review
of that execution record remains to be recorded. [Team verification status](../AI_AUDIT.md#team-verification-status)

- [x] Implement and evaluate the five independent edits with fixed models.
- [x] Apply all five edits to one copy and compare surviving packets fairly.
- [x] Save detection counts, false alarms, settings, label provenance, and commands.
- [x] Complete Rojan's final reading and review of the updated report and documents.
- [x] Rerun each of the six conditions independently for both models and retain
  the commands, JSON comparisons, and test logs. Executed by Codex.
- [ ] Record another teammate's independent verification of the final rerun evidence.
- [x] Record Rojan's local runs, earlier notebook/Wireshark checks, and confirmed
  review of the reported results. [AI audit](../AI_AUDIT.md)
- [x] Record Raj's literature review in audit entries 10 and 14. The later paper
  reuses IoT-AD recordings for privacy research. [References](../README.md#research-references)
- [ ] Update/rehearse the presentation using the final six-condition results.
  The linked baseline slides predate the all-five experiment.
- [ ] Commit and push the reviewed code, report, saved evidence, and audit.
- [ ] Confirm submission of the proposal PDF and human-written Quanta article,
  deliver the presentation, submit the final repository, and complete peer feedback.

The completed experiments establish the behavior of these fitted packet models
on the stated recordings. Exact reproduction of the original published system
remains limited by the missing artifacts. The report documents that adaptation
for assessment alongside the original proposal.
