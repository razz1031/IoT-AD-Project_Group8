# Scapy experiment plan: original versus disturbed traffic

Scope confirmed October 18, 2026 from the team's proposal pasted by the user.
This plan supersedes this note's earlier recommendation to make a new timing
detector the main project. No disturbance generator or research comparison has
been implemented yet.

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

## What we will compare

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

## What the code currently establishes

- `original/preprocess.py:10` exports packet timestamps.
- `original/trainandtest.py:67` and `original/validation.py:54` select only
  `DestinationPort`, `Length`, and `FlagValue`. If packet bytes, order, and the
  rest of preprocessing are unchanged, timestamp-only edits leave those model
  inputs unchanged. Verify this on a real capture and report it as a limited
  invariance result; do not quietly add timing features to force an effect.
- Training currently uses kNN while validation expects a differently named
  random-forest model. Align the saved-model path and algorithm before experiments.
- Prepared inputs and trustworthy label provenance still need establishing.
  A capture name or device-class label is not automatically an anomaly label.

## First implementation steps

1. Explain the existing preprocessing and label creation. Inspect one small
   recording and identify supported labels and independent capture/session groups.
2. Adapt only the integration needed to run the selected released baseline in
   `our_work/`, preserving `original/`. Check small inputs with known expected
   behavior; record mismatches instead of assuming published scores will recur.
3. Add a Scapy round-trip control, then one explicitly defined timing disturbance.
   Inspect before/after packets in Wireshark and with automated field checks.
4. Freeze the trained model, preprocessing, feature ordering, and any thresholds.
   Run original and modified held-out recordings through the same path.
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

## Next manageable deliverable

Inspect one real capture and the original preprocessing/labeling code, explain
the data flow, and establish a trustworthy baseline task. Then build the small
Scapy control and disturbance steps. Adding a timing detector is deferred.
