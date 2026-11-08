# What happened when we changed the network traffic?

Group 8 · CS 4371 Computer System Security · Fall 2026

We tested how a fixed detector responds to edits in recorded IoT traffic. We
compared clean packets with five individual edits and, in a follow-up, applied
padding and TCP reset to the same packets. Each model classified packets as
benign or malicious using the first TCP port, the full frame length, and the
TCP flags.

[Baseline demo slides and speaker notes](presentation/Group_8_IoT_AD_Final_Demo.pptx) ·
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

### Reproduce the results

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
exactly, and all 10 automated tests passed. The separate Govee demo confirmed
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

## Team completion checklist

- [x] Review the notebook output and check the combined capture in Wireshark.
  Rojan Regmi confirmed both on November 7. [AI audit](../AI_AUDIT.md#log)
- [ ] Rerun the demo, compare the predictions with the saved results, and record
  who verified them. [AI audit](../AI_AUDIT.md)
- [ ] Read and verify the two citation relationships. The later preprint uses
  the original IoT-AD traces for a new privacy experiment. [Research references](../README.md#research-references)
- [ ] Confirm submission of the separate one-page proposal PDF and the
  human-written Quanta article. The filled proposal was available here.
- [ ] Present Tasks 4–6, submit the reviewed repo, and complete peer feedback.
