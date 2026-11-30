# Scapy experiment plan: original versus disturbed traffic

These are historical planning notes. Use [the command guide](../../../TEST_COMMANDS.md)
for current runs. The separate Govee reference prototype described below has
been removed; its dated evidence remains available.

This is the October 18 plan and the notes we used while developing the
experiment. For what we actually ran and found, read the
[final report](../../reports/FINAL_REPORT.md). The final study used a newly fitted classifier
because the original saved detector was unavailable.

## November 22 completion update

The traffic comparison is complete for the adapted packet-classifier scope.
The final experiment runs five independent edits and one condition combining
all five. Each trained kNN or rebuilt forest is held fixed while its clean and
modified inputs are compared. The combined order is delay, padding, RST,
dropping, then duplication, with one score per surviving source packet.

Rojan confirmed review of the reported results on November 22. His individual
forest commands and later both-model six-condition batch have terminal evidence;
AI-assisted reruns remain attributed separately. His batch log also records all
11 unit tests passing. The latest findings consolidate the already measured
results, without adding a model or changing the experiment. [Final report](../../reports/FINAL_REPORT.md) and [AI audit](../../../AI_AUDIT.md) hold the
current findings and verification status. Earlier planning notes below retain
their historical dates.

The original prepared CSV and fitted validation model were unavailable. The
final accuracy measurements use labeled IoT-23 excerpts and newly fitted
released packet methods. The original author recording was used for prediction
changes without assumed labels. These adaptations are documented against the
proposal. Fragmentation and the other optional follow-up ideas were not added
to the selected five-test implementation.

## Main goal

**How do controlled traffic delays and disturbances affect the released IoT-AD
implementation's anomaly detection performance?**

Establish a working baseline on original recordings, use Scapy to modify copies,
and run both input conditions through the same trained detector and preprocessing.
The experimental change is the traffic, not the detection algorithm. An observed
effect, no effect, or deterioration is a valid finding when supported by checks.
An improvement over the original paper is not a required or guaranteed outcome.

Hardware is not required for this offline study. The scope does not demonstrate
live camera/light behavior, device recovery, or physical rollback.

## What we planned to compare

| Input condition | Processing | Question |
| --- | --- | --- |
| Original held-out PCAP | One fixed IoT-AD model and feature pipeline | What is the baseline result? |
| Scapy round-trip control | The same model and pipeline | Does reading/writing alone alter the result? |
| Disturbed copy of that PCAP | The same model and pipeline | Do controlled changes affect predictions or justified metrics? |

Do not retrain the detector separately for each condition. Document necessary
portability/integration fixes and apply the same versions to both paths. State
which released components actually run; a packet-only baseline is not proof of
reproducing the entire published framework. Other research systems are background
references, not extra experimental baselines.

### Final answer from the measurements

Padding changed 320 released-script kNN decisions and increased both malicious
catching and false alarms. RST caused 24 more forest misses. Delay, dropping,
and duplication did not change the compared source decisions. The all-five
condition changed 288 kNN and 20 forest decisions on 909 surviving packets.
The notebook fixed extraction compatibility; the original saved fit remains
unavailable. [Findings summary](../../reports/FINAL_REPORT.md#findings-summary) explains all
counts and limits, including why these tests do not recognize five attack types.

## What we found in the released code

### Paper design versus released packet scripts

The accepted paper describes grouping packet exchanges into device events and
comparing each event's packet set with previously learned signatures. Its event
features include ports, packet lengths, TCP flags, event duration, and packet
direction. It evaluates Random Forest, kNN, Decision Tree, and Autoencoder models
and reports detection and resource measures. The paper discusses multiple data
sources, including MUD, Mon(IoT)r, PingPong, and an authors' 12-device testbed.
This is the paper's described framework; it does not mean every part is present
as a ready-to-run artifact in this repository.

The inspected local packet scripts use only `DestinationPort`, `Length`, and
`FlagValue`. That is a narrower packet-classification path than the full
event-signature design described in the paper. The team's current experiment
must state which path it actually manages to run and must not call a narrow
baseline a full reproduction.

- `original/preprocess.py:10` exports packet timestamps.
- `original/trainandtest.py:67` and `original/validation.py:54` select only
  `DestinationPort`, `Length`, and `FlagValue`. If packet bytes, order, and the
  rest of preprocessing are unchanged, timestamp-only edits leave those model
  inputs unchanged. Verify this on a real capture and report it as a limited
  invariance result; do not quietly add timing features to force an effect.
- Training uses kNN while validation expects a differently named random-forest
  model. We did not change those scripts.
- The original prepared inputs were unavailable. The [IoT-23 notes](../../data/iot23/README.md)
  record how labels were assigned for the adaptation. A capture name alone
  does not establish an attack label.

## Checklist we used to plan the comparison

1. Explain the existing preprocessing and label creation. Inspect one small
   recording and identify supported labels and independent capture/session groups.
2. Adapt only the integration needed to run the smallest honest baseline in
   `our_work/`, preserving `original/`. Check small inputs with known expected
   behavior; record mismatches instead of assuming published scores will recur.
3. Inspect the existing Scapy outputs in Wireshark and retain automated checks
   and manifests as evidence that the intended offline edits occurred.
4. Freeze the model, preprocessing, feature order, and thresholds. Run original
   and modified held-out recordings through exactly the same processing path.
5. Save commands, predictions, supported metrics, transformation settings, and
   limitations so another teammate can reproduce the demonstration.

## Controlled disturbances and verification

Start with changes to inter-packet gaps, with fixed seeds and documented strengths.
Measure the actual changed gaps after saving. Adding the same constant to every
timestamp preserves all relative timing and is a negative control, not a delay
disturbance. Maintain chronological order unless reordering is the chosen test.

Keep source recordings unchanged. Save a manifest with input hash, seed, selected
packet indices, parameters, and original/modified timestamps. Re-read outputs and
check packet counts, bytes, ordering, flow identities, and unintended changes.

Packet omissions or duplicates are possible later tests, after the baseline and
timing check. Explain what each transformation changes in the selected detector's
inputs. Removing packets from a file represents missing observations; it does not
simulate a live TCP session's retransmissions or device responses.

### Implemented and smoke-tested tool (October 31, 2026)

`our_work/scripts/pcap_modifier.py` now provides five independent options and an
`--test all` mode. Every option starts from the same input capture and writes a
new PCAP plus a JSON manifest. The transformations are incremental timing delay,
payload-byte append, every-Nth packet removal, every-Nth packet duplication, and
TCP-flag setting. The tool never edits `original/` and refuses to overwrite
outputs without `--overwrite`.

Expected feature relationship from the inspected released scripts:

- Length and TCP-flag changes directly affect selected packet features.
- Timestamp delay is not included in the scripts' selected three features, so
  unchanged predictions are plausible and useful to report.
- Drop/duplicate changes record count and packet sequence. Whether those affect
  the detector depends on how its preprocessing groups packets; inspect the full
  pipeline before interpreting a result.
- The script doesn't label modified packets as attacks and does not change the
  destination port. Six unit tests passed. Running `--test all` on
  `original/Dataset/Profile trace/Govee.pcap` (207 packets) wrote five separate
  variants: delay 207, length 207 (205 changed, 2 skipped), drop 187, duplicate
  227, and TCP flags 207 (162 changed, 45 non-TCP skipped). Output manifests,
  hashes, counts, and the intended timestamp/length/flag changes were checked.
  Scapy emitted macOS `/dev/bpf0` MAC-resolution warnings in the synthetic tests;
  the offline outputs and tests still completed. A Wireshark review has not been
  recorded, and none of these checks runs the detector.

The team chose not to use MUD annotations for the initial smoke test. The
metadata files were briefly added for possible later study, then removed at the
user's request because they are not needed for the Govee demo and the matching
raw PCAP is absent. Reacquire them only if the team chooses MUD as a dataset. The
207-packet Govee capture is a tool check, not a trusted labeled research dataset.
No anomaly accuracy, false-alarm rate, or attack-detection result can be inferred
from it.

### Paired-PCAP disturbance verification (November 1, 2026)

`our_work/scripts/verify_disturbances.py` compares each generated Govee output
with its source and checks the expected change. All five checks passed; the saved
report is `our_work/verification/archive/pcap-disturbance-verification.json`:

| Change checked | Observed result |
| --- | --- |
| Delay | All 206 inter-packet gaps increased by 100 ms (maximum timestamp error 0.00000019 s) |
| Length | 205 packets grew by 1 byte; 2 were unchanged |
| Drop | 207 to 187 packets; the expected 20 every-tenth packets were removed |
| Duplicate | 207 to 227 packets; the expected 20 packets were duplicated |
| TCP flags | All 162 TCP packets have `R`; 45 non-TCP packets are unchanged |

This is a paired-file check against changes that our script intentionally
inserted. It is **not** IoT-AD making anomaly predictions, and it does not show
that the changes are attacks or that the published detector catches them.

### Separate reference-signature detector prototype (November 1, 2026)

At the user's request, `our_work/scripts/baseline_signature_detector.py` was
added as a small, separate detector prototype. It compares each PCAP to one clean
reference and reports changed packet count/order, lengths, TCP flags, direction,
and inter-packet timing. It is an exact-reference checker inspired by IoT-AD's
event-signature idea; it is not the authors' trained ML model, full
event-identification pipeline, device-interaction validation, or rollback
system. A capture is treated as one trace because the supplied sample has no
event-boundary labels.

On the 207-packet Govee reference, it reported MATCH for the original and raised
the expected alert for each derivative: timing, packet length, missing packets,
duplicate/replayed packets, and TCP flags. Results are saved in
`our_work/verification/archive/demo-results.json`. The one-command runner regenerated
the variants and report. All nine unit tests passed, including the demo flow,
clean-reference behavior, and five-disturbance detector tests.
This proves the prototype recognizes deliberate edits in these paired files.
It does not measure generalization, false alarms on ordinary variation, or
anomaly-detection accuracy; there is only one reference capture and the edits
are known in advance.

The previously downloaded MUD metadata contained attack-window CSVs and
packet/flow records, but it has been removed from this project. The corresponding
raw daily PCAPs are also absent. Earlier size checks found full captures of about
3.53 GB and 1.29 GB; do not download them unless the team selects MUD and first
identifies a manageable labeled segment. The metadata alone cannot supply the
packet bytes required for the five Scapy edits.

## Evaluation and honest conclusions

- Split by capture/session before generating modified copies. Keep an original
  and all of its derivatives in the same partition; never train on a sibling
  of a test capture. Fit preprocessing using training data only.
- Compare paired predictions on the same source recordings. Repeat randomized
  edits with fixed seeds and summarize across independent recordings.
- Use accuracy, precision/recall, F1, and false alarms only when verified labels
  and the prediction unit support them. Device classification scores must not
  be presented as anomaly detection accuracy.
- Preserve original labels when the experimental assumption justifies it. Record
  injected disturbances separately. A delay does not automatically become an
  attack label or prove a physical malfunction.
- With unknown labels, report prediction changes and feature invariance as a
  limited sensitivity study; do not claim measured anomaly detection performance.
- Processing runtime and memory may be measured separately. A timestamp edit
  does not make an offline classifier wait unless replay logic explicitly does so.
- Verify AI code with small controlled samples, automated checks, and Wireshark.
  Record checks in AI_AUDIT.md, leaving human verification pending until performed.

## Optional follow-up after the proposed experiment

The earlier suggestion was to add a per-flow timing score and evaluate tolerance
to ordinary jitter. This is a possible separate extension if the baseline findings
justify it and the team chooses to expand scope. It is not the current main goal,
not required to complete the stated proposal, and has not been implemented.
If adopted, compare the original and extended detectors under a separately stated
protocol. Timing alone cannot establish the cause of a delay.

## Background references and course requirements

- [IoT-AD accepted preprint](https://arxiv.org/html/2306.06764v1): Section IV-B
  already describes event duration and direction. Do not claim the published
  design omitted timing because the selected released scripts omit it.
- [Scapy official usage guide](https://scapy.readthedocs.io/en/stable/usage.html#reading-pcap-files):
  packet inspection and PCAP reading/writing. Check implementation against the
  project's tested Scapy 2.6.1; no dependency upgrade has been made.
- [REAL-IoT, July 2025 preprint](https://arxiv.org/html/2507.10836v1) and
  [Out of Sync, Out of Sight, October 2026 preprint](https://arxiv.org/html/2610.02552v1)
  were previously inspected as related robustness/timing work. They are background
  candidates, not benchmark targets or evidence that our modification will help.

The course separately asks for verified scholarly lineage: earlier foundational
work and newer work acknowledging/building on IoT-AD. The newer background papers
above have not been verified to satisfy that citation relationship. Research
novelty and performance claims must be verified; a successful improvement is not
guaranteed. The final IEEE text was not checked for exact equivalence to the
accepted preprint. No new literature search or experiment was run for this scope
correction.

## Where the plan landed

We fitted one model on labeled IoT-23 data and held out separate captures. We
verified the five edits with TShark, then used the same fitted model for the
clean files, their edited copies, and the original unlabeled author trace.
None of the IoT-23 predictions changed, but the RST edit changed 31 of 557
predictions on the author trace. See the [results](../../reports/FINAL_REPORT.md#what-we-found)
for the false-alarm rate and why we could not score the author trace.

The separate Scapy round-trip in the planning table was a proposed control.
The final comparison used exact field and timestamp checks on the saved
variants. Teammate inspection in Wireshark remains to be recorded. Adding
timing to the model and recovering the original fitted model were outside the
completed run.

## Final reading and team verification update

On November 22, Rojan explicitly confirmed reading all updated report and
documentation wording. His final reading/review is complete. Codex then ran
all five tests separately and the all-five combination for each model; all
12 commands matched saved evidence and all 11 unit tests passed. Existing
verification by other members is preserved. Another teammate's independent
review of the new execution record remains pending. [Team verification status](../../../AI_AUDIT.md#team-verification-status)
records the current scope and named checks.
