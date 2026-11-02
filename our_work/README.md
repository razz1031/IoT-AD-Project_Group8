# Our research work

This folder contains Group 8's additions to the IoT-AD research project. The
unaltered authors' implementation and data are in `../original/`.

| Location | What it contains |
| --- | --- |
| [RESEARCH_PROGRESS.md](RESEARCH_PROGRESS.md) | Current milestone, evidence, decisions, session history, and exact next step |
| [SCAPY_RESEARCH_OPTIONS.md](SCAPY_RESEARCH_OPTIONS.md) | Paper-versus-code scope, five Scapy disturbances, experiment controls, and next baseline step |
| [ORIGINAL_PIPELINE_AUDIT.md](ORIGINAL_PIPELINE_AUDIT.md) | Missing author CSV/model artifacts, training-validation mismatch, and honest demo limits |
| [../requirements.txt](../requirements.txt) | The only installation file for the current offline experiment |
| [DEPENDENCY_COMPATIBILITY.md](DEPENDENCY_COMPATIBILITY.md) | Tested versions, optional dependency history, and all six archived requirement snapshots |
| `scripts/verify_environment.py` | Core compatibility and fixture checks |
| `scripts/verify_neural.py` | Legacy neural import and small synthetic training probe |
| `scripts/verify_hardware_imports.py` | Imports and API names only; no device communication |
| `verification/` | Saved evidence from checks, plus original-file provenance |
| `scripts/pcap_modifier.py` | Creates separate PCAP copies for five controlled traffic tests |
| `scripts/verify_disturbances.py` | Checks the five edits by comparing each output to its clean source; not an anomaly detector |
| `scripts/baseline_signature_detector.py` | Prototype that compares a PCAP with one clean reference and flags changed signature features |
| `scripts/run_demo.py` | One-command runner that creates the five variants, checks them, and saves a results report |
| `tests/test_pcap_modifier.py` | Tests the five edits on small synthetic packets |
| `tests/test_baseline_signature_detector.py` | Checks the prototype against clean input and five known changes |
| `tests/test_run_demo.py` | Checks the one-command demo from input PCAP through saved result report |
| `outputs/pcap_disturbances/` | Default output directory; generated captures/manifests are ignored by Git |

The verification scripts, Scapy modifier, and signature detector are our tools.
They are not the authors' application code. The new detector is a one-reference
prototype; the authors' trained detector and preprocessing are not yet running.
The [pipeline audit](ORIGINAL_PIPELINE_AUDIT.md) records the inspected missing
artifacts and why we are not assigning attack labels from filenames alone.
MUD annotations are not included; the current Govee demo does not use them.

Our main task is to modify copies of recordings with Scapy and compare original
and disturbed inputs through the same trained IoT-AD detector. An algorithm
improvement is optional later. No physical hardware or extra research-system
benchmarks are required for this agreed experiment.

Run the complete demonstration from the repository root after installing `requirements.txt`:

```bash
python -m our_work.scripts.run_demo --overwrite
python -m unittest discover -s our_work/tests -v
```

The demo writes the five PCAPs under `our_work/outputs/pcap_disturbances/` and
the result report to `our_work/verification/demo-results.json`.

The command writes one modified PCAP and one JSON settings manifest per test.
Each condition starts from the original capture. Defaults add 100 ms to each
inter-packet gap, append one `00` byte to IP/TCP or IP/UDP packets, remove every
10th packet, duplicate every 10th packet, or set TCP flags to `R`. Tune them with
`--delay-ms`, `--append-hex`, `--every`, and `--tcp-flags`. The script refuses to
overwrite output unless `--overwrite` is passed and never edits `../original/`.

These are controlled traffic changes, not ground-truth attacks. Nine unit tests
passed, and the command was run on the 207-packet Govee profile capture. See
[research progress](RESEARCH_PROGRESS.md) for packet counts and checks. These
checks do not establish the authors' detector baseline or research results. The
separate prototype can compare the five outputs to the exact Govee source, but
ordinary traffic variation and false alarms have not been evaluated.

The project README lists the scholarly references and their verified citation
relationships. A 2026 paper cites IoT-AD, but current accessible evidence does
not establish that it builds on IoT-AD's findings; that rubric item remains open.

Compare the five outputs with the original Govee PCAP:

```bash
python -m our_work.scripts.verify_disturbances \
  --source "original/Dataset/Profile trace/Govee.pcap" \
  --output-dir our_work/outputs/pcap_disturbances \
  --report our_work/verification/pcap-disturbance-verification.json
```

This checker verifies the intended file changes. It is not IoT-AD and does not
claim the changed packets are attacks. The authors' detector baseline is still
the next research milestone.

Compare captures with the separate prototype:

```bash
python -m our_work.scripts.baseline_signature_detector \
  --reference "original/Dataset/Profile trace/Govee.pcap" \
  --input "original/Dataset/Profile trace/Govee.pcap" \
  --input our_work/outputs/pcap_disturbances/Govee.delay.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.length.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.drop.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.duplicate.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.tcp-flags.pcap \
  --json our_work/verification/baseline-signature-detector-results.json
```

The prototype matched the clean reference and flagged each deliberate change.
It compares against one exact capture; it is not the paper's trained ML detector
and does not determine whether traffic is malicious.
Run setup commands from the repository root, following [the main README](../README.md).
The existing team audit is [AI_AUDIT.md](../AI_AUDIT.md).

Resume from the exact next step in [RESEARCH_PROGRESS.md](RESEARCH_PROGRESS.md).
Coding assistants should read [AI_README.md](../AI_README.md) and the root
[AGENTS.md](../AGENTS.md), then update the progress snapshot and history after
substantive work. The AI audit records course verification; the progress log
records the research work itself.
