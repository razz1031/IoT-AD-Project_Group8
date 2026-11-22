# Our research work

Start with the [findings summary](FINAL_REPORT.md#findings-summary) and
[full detection tables](FINAL_REPORT.md#detection-counts-for-the-final-six-tests). This folder contains Group
8's experiment and evidence. The authors' source and captures are in
`../original/`.

| Location | What it contains |
| --- | --- |
| [TEST_COMMANDS.md](TEST_COMMANDS.md) | One-page commands for modification, detection, changing the delay, and checking results |
| [FINAL_REPORT.md](FINAL_REPORT.md) | Consolidated findings, full before/after detection results, course links, limitations, and team checklist |
| [presentation/local_results.html](presentation/local_results.html) | Displays caught, missed, false alarms, normal accepted, and accuracy for each test and both models |
| [data/iot23/](data/iot23/README.md) | Bundled PCAP excerpts and label provenance |
| [scripts/trainandtest.py](scripts/trainandtest.py) | Runs five independent edits or one all-five combination with fixed kNN or Random Forest models |
| [scripts/prepare_iot23.py](scripts/prepare_iot23.py) | Extracts release-compatible fields and builds documented excerpts |
| [RESEARCH_PROGRESS.md](RESEARCH_PROGRESS.md) | Current milestone, evidence, decisions, session history, and exact next step |
| [SCAPY_RESEARCH_OPTIONS.md](SCAPY_RESEARCH_OPTIONS.md) | Original experiment plan, traffic edits, and how the final study differed |
| [ORIGINAL_PIPELINE_AUDIT.md](ORIGINAL_PIPELINE_AUDIT.md) | Missing author CSV/model artifacts, training-validation mismatch, and honest demo limits |
| [../requirements.txt](../requirements.txt) | The only installation file for the current offline experiment |
| [DEPENDENCY_COMPATIBILITY.md](DEPENDENCY_COMPATIBILITY.md) | Tested versions, optional dependency history, and all six archived requirement snapshots |
| `scripts/verify_environment.py` | Core compatibility and fixture checks |
| `scripts/verify_neural.py` | Legacy neural import and small synthetic training probe |
| `scripts/verify_hardware_imports.py` | Imports and API names only; no device communication |
| `verification/` | Saved evidence from checks, plus original-file provenance |
| [pcap_extraction.ipynb](pcap_extraction.ipynb) | Exports one capture to the released preprocessor's six CSV columns |
| `scripts/pcap_modifier.py` | Creates independent edits and a combined-all copy with original packet IDs |
| `scripts/verify_disturbances.py` | Checks the five edits by comparing each output to its clean source; not an anomaly detector |
| `scripts/baseline_signature_detector.py` | Prototype that compares a PCAP with one clean reference and flags changed signature features |
| `scripts/run_demo.py` | One-command runner that creates the five variants, checks them, and saves a results report |
| `tests/test_pcap_modifier.py` | Tests the edits and saved-file packet mapping after combining all five |
| `tests/test_baseline_signature_detector.py` | Checks the prototype against clean input and five known changes |
| `tests/test_run_demo.py` | Checks the one-command demo from input PCAP through saved result report |
| `outputs/pcap_disturbances/` | Default output directory; generated captures/manifests are ignored by Git |

The [paired study](FINAL_REPORT.md) is the main research demo. It compares
predictions on clean and edited traffic using one fixed model trained on
labeled IoT-23 captures. It also tests how predictions change on one unlabeled
recording from the authors. The [pipeline audit](ORIGINAL_PIPELINE_AUDIT.md)
explains why we could not run the original fitted detector.

The final six-condition comparison is complete for the documented adapted
scope. It uses the authors' kNN training script and rebuilt forest with new fits
on labeled IoT-23 traffic. Rojan confirmed review of the reported results on
November 22. [Detection tables and remaining course actions](FINAL_REPORT.md#completion-and-verification)
are in the final report. Use [the saved single-test and six-test commands](../README.md#run-one-test-or-all-five-combined)
to run the model evaluation, and [the local results page](presentation/local_results.html)
to display the reports.

The Govee reference demo below is a separate, smaller check. It confirms that
the five file edits are visible when compared with one reference capture.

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

These are controlled traffic changes rather than labeled attacks. The Govee
reference prototype checks one 207-packet recording. The paired study above
uses independent labeled excerpts and answers a different question.

Compare the five outputs with the original Govee PCAP:

```bash
python -m our_work.scripts.verify_disturbances \
  --source "original/Dataset/Profile trace/Govee.pcap" \
  --output-dir our_work/outputs/pcap_disturbances \
  --report our_work/verification/pcap-disturbance-verification.json
```

This checker verifies the intended file changes. It is not IoT-AD and does not
claim the changed packets are attacks.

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

## Final reading and team verification update

On November 22, Rojan explicitly confirmed reading all updated report and
documentation wording. His final reading/review is complete. AI-assisted terminal automation then ran
all five tests separately and the all-five combination for each model; all
12 commands matched saved evidence and all 11 unit tests passed. Existing
verification by other members is preserved. Another teammate's independent
review of the new execution record remains pending. [Team verification status](../AI_AUDIT.md#team-verification-status)
records the current scope and named checks.

## Consolidated findings update — November 22

The final report now brings together the unedited baseline, all five individual
tests, both combinations, converter findings, original-script validation,
false-alarm interpretation, and limits. The first reference prototype remains
separate from the two packet classifiers. The report explains why unchanged
predictions do not show edit recognition, and why increased recall alone does
not establish a useful detector.

Rojan's later [both-model batch evidence](verification/rojan-both-models-verification-2026-11-22.json)
adds personal execution of both six-condition suites and 11 passing tests to
the earlier forest helper runs. Previous historical checks remain preserved.
The latest report wording and additional teammate verification remain open;
use the [completion checklist](FINAL_REPORT.md#completion-and-verification).
