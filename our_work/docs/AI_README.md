# Project handoff

This is Group 8's CS 4371 IoT-AD project. Read `AGENTS.md`, the
[main README](../../README.md), and the current section of
[research progress](RESEARCH_PROGRESS.md) before changing the project.
Check the working directory, branch, local changes and remote state first.
Leave commits and pushes to the user unless explicitly requested.

## Active experiments

1. **MUD replication:** `our_work/scripts/reproduce_mud.py` runs the unchanged
   authors' kNN trainer using an included sample from a benchmark evaluated in
   the paper. Labels join publisher annotations with attacker/device endpoints,
   ports, flags and times. Training and external test source packets are disjoint.
   The 800-packet test has TP 400, FN 0, FP 0, TN 400. This is a two-device local
   TCP SYN sample; its two attack signatures occur in fitting. Do not call its
   100% a full-paper reproduction, improvement, or unseen-attack result.
   See [the full protocol](../reports/MUD_REPRODUCTION.md).
2. **Traffic-edit study:** `our_work/scripts/trainandtest.py` compares original
   and edited IoT-23 traffic with a fixed fitted kNN or rebuilt Random Forest.
   The five edits are delay, padding, drop, duplicate and TCP RST, plus all five
   combined. Keep original packet identities aligned after dropping/duplication.
   These controlled edits do not supply attack labels. See
   [the report](../reports/FINAL_REPORT.md) and [commands](TRAFFIC_TEST_COMMANDS.md).

## Boundaries

- Preserve `original/`. Its 46-file hash manifest is in
  `our_work/verification/source/upstream-copy-manifest.json`. The excluded local
  `DeviceStateData.py` contains device keys and must not be committed.
- Do not modify labels, training boundaries, features or expected counts merely
  to improve a reported score. Preserve raw evidence and distinguish classifier
  predictions from verified ground truth.
- The supplied testbed's earlier 98.53% run classified devices, not anomalies.
  Its runner and the old setup probes are now in `our_work/archive/scripts/`.
  The Govee reference prototype and demo runner were removed.
- The optional HTML page displays IoT-23 results. It is not a live detector or
  the MUD result. No physical IoT devices are required by the active workflows.
- Keep `requirements.txt` as the single dependency file. Current generated
  results are ignored by Git; the included data and dated verification records
  support reruns. Historical notes and reports stay available.
- The shared `evaluation.py` computes metrics for both studies. Do not make MUD
  depend on the IoT-23 experiment runner for those counts.

## Verification and handoff

Run the eight retained packet-modifier tests after relevant changes. For shared
model/evaluation changes, rerun MUD and both IoT-23 suites and compare them with
saved reports. Changes in source versions, data, labels or methodology require
an explicit explanation; matching a percentage alone is insufficient.

Keep the current progress note and useful commands accurate. Preserve existing
AI attribution and verification history. Never invent a person's verification,
reading, presentation or submission. Human review of the new MUD result remains
pending in the [team audit](../../AI_AUDIT.md).

The accepted preprint is at <https://arxiv.org/html/2306.06764v1>. The original
source inspected is <https://github.com/Hasniuj-Zahan/IoT-anomaly-detector/tree/482ed7f600287c487cd7685e5843bc7696c8d566>.
Do not claim exact verification of the final IEEE text or the unrecovered full
published experiment.
