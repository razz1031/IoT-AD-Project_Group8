# IoT-AD-Project_Group8

CS 4371 Computer System Security, Fall 2026.

We completed an offline traffic-sensitivity study: five separate edits and one
all-five combination, using freshly trained kNN and Random Forest methods from
the authors' released code. Each fitted model stayed fixed between original and
edited test traffic. Accuracy uses labeled IoT-23 excerpts from captures excluded
from training. This is an adaptation, not a full reproduction of IoT-AD.

The unedited test set had 500 malicious and 509 normal packets. kNN caught
267 malicious packets, missed 233, and raised 413 false alarms (36.0% accuracy).
The forest caught 499, missed one, and raised 238 false alarms (76.3% accuracy).

One extra byte made kNN catch all 500 malicious packets, but it also wrongly
flagged 500/509 normal packets. RST flags caused 24 extra malicious misses in
the forest. Delay, dropping, and duplication left the compared source packets'
decisions unchanged. Those unchanged decisions do not mean the models detected
the edits. They classify packets using port, length, and TCP flags.

All five together left 909 source packets. Against the same survivors, kNN
went from catching 239/450 to 450/450 malicious packets, with false alarms rising
from 373/459 to 450/459. Forest went from 449/450 to 429/450 caught, while false
alarms stayed at 212/459. The earlier padding-plus-RST pair matched padding
alone for kNN and RST alone for forest on every labeled test packet.

The supplied notebook resolved extraction and matched all 809 archived rows.
It did not replace the unavailable original training CSV or fitted validation
model. The authors' unchanged validation script did match our rebuilt forest
on all 1,009 clean and 1,009 RST packets. The separate original-recording check
has no trusted labels, so it reports sensitivity rather than accuracy.

Rojan's terminal evidence records all six individual forest commands and a
later six-condition batch for both models, plus 11 passing unit tests. Both
presentation reports match archived evidence byte for byte. The research and
report are complete for this scope; review of the latest wording, another
teammate's verification, presentation preparation, and course submission remain
listed in the checklist. Changes remain under the user's commit/push control.

[Findings summary](our_work/FINAL_REPORT.md#findings-summary) ·
[All six detection tables](our_work/FINAL_REPORT.md#detection-counts-for-the-final-six-tests) ·
[Commands](our_work/TEST_COMMANDS.md) · [Completion checklist](our_work/FINAL_REPORT.md#completion-and-verification)

## Start here

| Reader or task | Read this |
| --- | --- |
| Coding assistant starting or resuming work | [AGENTS.md](AGENTS.md), then [AI_README.md](AI_README.md) |
| Run individual tests, change the delay, or check all six conditions | [Test command reference](our_work/TEST_COMMANDS.md) |
| Run the final demo and review Tasks 4–6 | [Final report and team checklist](our_work/FINAL_REPORT.md) |
| Current research status and exact next step | [Research progress](our_work/RESEARCH_PROGRESS.md) |
| Install or rerun checks | Setup sections below; use only [requirements.txt](requirements.txt) |
| Dependency failures or older environment versions | [Dependency report](our_work/DEPENDENCY_COMPATIBILITY.md) |
| Why the original saved pipeline needed adaptation | [Original pipeline audit](our_work/ORIGINAL_PIPELINE_AUDIT.md) |
| Course record of AI contributions and human checks | [AI_AUDIT.md](AI_AUDIT.md) |

Open this team repository as the workspace for a new coding chat, or explicitly
ask the assistant to read `AI_README.md`. Keep research state in the progress log
and append evidence after substantive work. The AI guide explains that update
routine; these Markdown files do not update themselves while the project is idle.

## How we checked the work

- **Packet conversion:** The adapted [notebook](our_work/pcap_extraction.ipynb)
  reproduced all 809 saved extraction rows from `10action1.pcap`.
- **Traffic edits:** TShark checked the saved capture files. The padding fix
  was necessary because the first version changed the bytes while leaving the
  recorded length unchanged.
- **Research demo:** The run from this checkout matched
  [the saved combined results](our_work/verification/paired-study-with-reference.json)
  byte for byte. Both current six-condition JSON reports also match their
  saved evidence, and all 11 automated tests passed. Rojan's executed runs and
  confirmed output review are recorded in the [AI audit](AI_AUDIT.md).

The earlier environment and Govee reference checks are in the
[research history](our_work/RESEARCH_PROGRESS.md). Govee checks that the
edits are visible against one reference; it does not measure attack detection.

## Source and tested platform

- [Accepted preprint](https://arxiv.org/abs/2306.06764) and
  [authors' repository](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector).
- Inspected upstream commit: `482ed7f600287c487cd7685e5843bc7696c8d566`.
- Earlier paired study: Python 3.10.6, Scapy 2.6.1, scikit-learn 1.2.2 and
  TShark 4.6.9 on Apple Silicon macOS 26.7.3. The November 22 local presentation
  runs use Python 3.10.6 and Homebrew TShark 4.6.10.
- Earlier compatibility checks used Apple M1 macOS 15.4.1 with Python 3.10.6
  and Tk 8.6. See the [dependency report](our_work/DEPENDENCY_COMPATIBILITY.md)
  for exactly what ran.

## Research references

1. **Foundational work cited by IoT-AD:** R. Trimananda, J. Varmarken,
   A. Markopoulou, and B. Demsky, “Packet-Level Signatures for Smart Home Devices,” NDSS 2020.
   [Proceedings](https://www.ndss-symposium.org/ndss-paper/packet-level-signatures-for-smart-home-devices/).
   PingPong identifies events from sequences of packet lengths and directions.
   IoT-AD cites PingPong and uses its dataset in evaluation; IoT-AD also
   addresses the propagation and recovery of abnormal device behavior.
   See [IoT-AD Sections II and V](https://arxiv.org/html/2306.06764v1).
2. **Current paper:** H. Zahan, M. W. Al Azad, I. Ali, and S. Mastorakis,
   “IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices,”
   *IEEE Internet of Things Journal*, 11(1), 478–489, 2024.
   [DOI](https://doi.org/10.1109/JIOT.2023.3285714) · [Author preprint](https://arxiv.org/abs/2306.06764).
3. **Contemporary work using IoT-AD's traces:** D. A. Worae and S. Mastorakis,
   “Hiding in Plain Sight: An IoT Traffic Camouflage Framework for Enhanced
   Privacy,” 2025 research preprint. [Full text](https://arxiv.org/html/2501.15395v1).
   Section V cites IoT-AD as reference [39], uses its packet traces as one of
   three evaluation datasets, and pairs 7,231 original samples with obfuscated
   counterparts. This extends use of IoT-AD's released evidence to measure how
   padding and delay obscure devices and activities. It evaluates a different
   target and feature pipeline; it does not extend or reproduce IoT-AD's
   detection/recovery implementation. This is a direct dataset and evaluation
   relationship. Raj's review is recorded in [audit entry 14](AI_AUDIT.md#log).

## Project layout

```text
IoT-AD-Project_Group8/
  README.md                    Human overview and setup
  AGENTS.md                    Instructions for coding assistants
  AI_README.md                 AI context and handoff guide
  AI_AUDIT.md                  Team verification log
  requirements.txt             One installation file for the current experiment
  original/                    Authors' code and dataset
    README.md                  Authors' original README
    Dataset/
    preprocess.py
    trainandtest.py
    ...                        Other original Python scripts
  our_work/                    Our additions and future research work
    README.md                  Guide to our files
    RESEARCH_PROGRESS.md        Live research state and session history
    SCAPY_RESEARCH_OPTIONS.md    Agreed experiment, controls, optional follow-up
    DEPENDENCY_COMPATIBILITY.md
    FINAL_REPORT.md             Demo, results, limitations, and team checklist
    data/iot23/                 Four labeled PCAP excerpts with source manifests
    scripts/                    Paired study, PCAP modifier, and check scripts
    tests/                     Small synthetic-packet tests for the modifier
    verification/              Saved results, logs, and source hashes
```

The original source and complete dataset were copied locally into `original/`,
preserving the authors' paths. `DeviceStateData.py` contains hardcoded device
keys and remains untracked/excluded from Git, so a fresh clone omits it. The
manifest describes the 46-file local import. Keep this directory as the baseline.
Our traffic modifier is in `our_work/scripts/pcap_modifier.py`; it creates
separate manifested copies for five offline tests without changing the detector.
It does not establish labels or research findings by itself.
The separate `IoT-anomaly-detector` checkout remains unchanged.

Read the [authors' README](original/README.md) for their documentation and
[our work guide](our_work/README.md) for our setup additions. Original file hashes
and the upstream commit are recorded in
[the copy manifest](our_work/verification/upstream-copy-manifest.json).

For the existing local project:

```bash
cd /Users/rojanregmi/Desktop/Security/4371/IoT-AD-Project_Group8
```

Clone the team repository with these commands. The final study files and
current documentation are still local until the team commits and pushes them.

```bash
git clone https://github.com/razz1031/IoT-AD-Project_Group8.git
cd IoT-AD-Project_Group8
```

No Git history was copied from the authors' checkout. The team repository keeps
its existing history. See the [research log](our_work/RESEARCH_PROGRESS.md) for the current local status.

## Install the core Python dependencies

Run from the team repository with a Python 3.10 interpreter that includes Tk:

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python -c "import tkinter; print(tkinter.TkVersion)"
```

`requirements.txt` is the single installation file for our current offline
PCAP experiment. It includes the exact direct and supporting versions from the
tested core environment. It is a pip freeze snapshot, not a hash-verified or
cross-platform lock. Scapy is used by our offline tool to inspect and modify PCAP
copies; it is not imported by the upstream scripts.

The previous core, neural, and hardware dependency files have been removed as
installation files. Their complete contents are preserved in the
[dependency report](our_work/DEPENDENCY_COMPATIBILITY.md) for future reference.
TensorFlow/Keras and live-device packages are not needed for this experiment
and are not installed by `requirements.txt`.

Tk is part of the interpreter installation, not a package to add with pip.
The local Homebrew Python 3.12.14 failed `import tkinter` because `_tkinter`
was absent. This does not establish that all Python 3.12 setups are incompatible.

## Run the final paired study

After installing the Python dependencies and [TShark](#install-tshark-separately),
run from the repository root:

```bash
python -m our_work.scripts.trainandtest --output-dir our_work/outputs/paired_study
cmp our_work/outputs/paired_study/results.json our_work/verification/paired-study-results.json
```

Everything needed to run the offline study is in the checkout, including the
[four attributed PCAP excerpts and their labels](our_work/data/iot23/README.md).
The runner fits one 5-nearest-neighbor classifier, writes the five disturbed
copies for each of two held-out captures, verifies the intended field changes
using TShark, and writes paired metrics to `results.json`. Use a new output
directory or pass `--overwrite` to regenerate a previous run.

The offline workflow has no server to deploy. It does not need root,
live capture, or IoT hardware. It does not run the original fitted detector,
evaluate device recovery, or establish attack robustness in general.
[Final report](our_work/FINAL_REPORT.md) explains the adaptation, split, metrics,
live-demo steps, and failure checks. It also gives the command to check
prediction sensitivity on an unlabeled trace from the authors' dataset.

## Run the released code follow-up

From the repository root with the same dependencies, run either model with
its own output directory. The first command executes the authors’ original
training script against a temporary CSV built from our labeled training captures.
The second fits a Random Forest using the authors’ released profile method.
Each command scores the same held-out packets and runs all five traffic edits.

```bash
python -m our_work.scripts.trainandtest --model author-knn \
  --output-dir our_work/outputs/paired_study/author-knn \
  --unlabeled-capture original/Dataset/10action1.pcap
python -m our_work.scripts.trainandtest --model author-random-forest \
  --output-dir our_work/outputs/paired_study/author-random-forest \
  --unlabeled-capture original/Dataset/10action1.pcap
```

[Results and validation check](our_work/FINAL_REPORT.md#follow-up-with-the-authors-scripts)

### Test padding and TCP reset together

Add `--include-combined-edit` and use a fresh output directory. This runs the
five original conditions plus one copy with both edits. Use either model from
the previous section.

```bash
python -m our_work.scripts.trainandtest --model author-random-forest \
  --include-combined-edit --output-dir our_work/outputs/paired_study/combined-forest \
  --unlabeled-capture original/Dataset/10action1.pcap
```

[Combined edit results](our_work/FINAL_REPORT.md#what-happened-when-we-combined-two-edits)

### Run one test or all five combined

The runner can generate and evaluate one edit on one held-out recording. For
example, this command recreates the 100 ms delay copy of `21-1` and compares its
predictions with the clean recording using the same fitted Random Forest:

```bash
.venv-presentation/bin/python -m our_work.scripts.trainandtest \
  --model author-random-forest --test delay --delay-ms 100 --test-capture 21-1 \
  --tshark /opt/homebrew/bin/tshark \
  --output-dir our_work/outputs/pcap_disturbances/delay-only --overwrite
```

Choose `delay`, `length`, `drop`, `duplicate`, or `tcp-flags` with `--test`.
Use `--delay-ms 1000` for a one-second extra gap. Omit `--test-capture` to evaluate
both held-out recordings. The runner prints caught malicious packets, misses,
false alarms, and prediction changes for each condition.

For five independent conditions plus a sixth with all five applied to the same
recording, use `--include-combined-all`. Run each model with its own directory:

```bash
.venv-presentation/bin/python -m our_work.scripts.trainandtest \
  --model author-random-forest --include-combined-all \
  --tshark /opt/homebrew/bin/tshark \
  --output-dir our_work/outputs/presentation-forest --overwrite
.venv-presentation/bin/python -m our_work.scripts.trainandtest \
  --model author-knn --include-combined-all \
  --tshark /opt/homebrew/bin/tshark \
  --output-dir our_work/outputs/presentation-knn --overwrite
```

The combined order is delay, padding, RST, dropping, then duplication. Duplicates
are inserted after every tenth surviving frame. Original packet IDs are retained
so only surviving source packets are scored, once each. This evaluates one
specific edit order. Use `--test combined-all` to run only that condition.
`--include-combined-edit` retains the earlier padding-plus-RST experiment.

## View local presentation results

After running the kNN and Random Forest commands with output directories
`our_work/outputs/presentation-knn` and `our_work/outputs/presentation-forest`,
serve the result page from the repository root:

```bash
.venv-presentation/bin/python -m http.server 8765 --bind 127.0.0.1 --directory our_work
```

Open <http://127.0.0.1:8765/presentation/local_results.html>. Switch detectors
to see each test type with malicious packets detected, missed packets, false
alarms, normal packets accepted, and accuracy after the edit. Select a test for
the paired before-and-after comparison. Technical input/prediction changes are
under a collapsed details section. After rerunning an experiment in Terminal, click
**Reload results**. The page reads the two generated JSON reports. Missing or
invalid files show an error. It displays aggregate packet results from recorded
traffic. Use Ctrl+C in the server terminal to stop serving the page.

## Optional original-data smoke demo

From the repository root, with the core environment active, run the complete
small demonstration with one command:

```bash
python -m our_work.scripts.run_demo --overwrite
```

It regenerates the five PCAP variants, compares each with the clean Govee
reference, and saves `our_work/verification/demo-results.json`. The checked run
matched the clean trace and flagged all five deliberate changes. This one-reference
prototype is not the authors' trained detector and does not establish malicious
traffic detection accuracy.

To generate the files or run the components separately:

```bash
python -m our_work.scripts.pcap_modifier \
  --input "original/Dataset/Profile trace/Govee.pcap" \
  --test all \
  --output-dir our_work/outputs/pcap_disturbances \
  --overwrite
python -m unittest discover -s our_work/tests -v
```

The tests are delay, packet-length increase, packet removal, packet duplication,
and TCP-flag changes. Each output includes a JSON manifest with the source hash,
settings, counts, and selected indices. Generated captures are ignored by Git.
The separate reference-signature prototype is run with:

```bash
python -m our_work.scripts.baseline_signature_detector \
  --reference "original/Dataset/Profile trace/Govee.pcap" \
  --input "original/Dataset/Profile trace/Govee.pcap" \
  --input our_work/outputs/pcap_disturbances/Govee.delay.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.length.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.drop.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.duplicate.pcap \
  --input our_work/outputs/pcap_disturbances/Govee.tcp-flags.pcap
```

It matched the clean reference and flagged the five deliberate changes. This is
a one-reference prototype, not the authors' trained detector. It has not been
tested on ordinary variation or evaluated with trusted attack labels. Without
verified labels, report feature/prediction changes rather than accuracy or
attack-detection claims.

## Install TShark separately

Install [Wireshark 4.6.9](https://www.wireshark.org/download.html) for the exact
tested TShark version. If Wireshark is in `/Applications`, expose its CLI tools
for the current shell:

```bash
export PATH="/Applications/Wireshark.app/Contents/MacOS:$PATH"
tshark --version
```

The compatibility run used TShark from a read-only official disk image. It did
not install Wireshark into `/Applications` or install packet-capture drivers.
Offline PCAP checks do not need live capture or administrator privileges.

## Convert a capture to CSV

Open [the adapted extraction notebook](our_work/pcap_extraction.ipynb) in
Jupyter or Cursor. With TShark available, run its cells from the project root
or from `our_work/`. It reads `original/Dataset/10action1.pcap` by default and
writes `our_work/outputs/pcap_extraction/10action1.csv`. To rerun, choose a fresh
output path. The notebook preserves the released preprocessor's fields and
does not assign training labels.

## Repeat the core verification

With the core environment activated and TShark available:

```bash
python our_work/scripts/verify_environment.py \
  --source original \
  --output-dir our_work/verification/local-core
```

If needed, provide an executable explicitly:

```bash
python our_work/scripts/verify_environment.py \
  --source original \
  --output-dir our_work/verification/local-core \
  --tshark /Applications/Wireshark.app/Contents/MacOS/tshark
```

The verifier uses temporary working directories, creates clearly synthetic
fixtures, and leaves the upstream checkout untouched. It intentionally records
known missing-input errors as `CONFIRMED_BLOCKER`. Exit 0 means the defined
compatibility checks behaved as expected; it does not mean the full system runs.
Read the result JSON and logs to distinguish passed checks from blocked/skipped
workflows. Unexpected failures produce a nonzero exit code.

Recorded evidence from this run is under [verification](our_work/verification/).
The generated fixtures and temporary models are not research/demo datasets.

## Optional dependency history

The optional neural and hardware packages are recorded in the
[dependency report](our_work/DEPENDENCY_COMPATIBILITY.md), along with full
historical environment snapshots and the remaining compatibility problems.
There is no second requirements file to choose for the current project.

The probes in `our_work/scripts/verify_neural.py` and
`our_work/scripts/verify_hardware_imports.py` remain available for later work.
They require their optional environments; they are not part of the core setup.
The hardware probe does not contact devices. The missing `lightgovee` module
remains unresolved, and full neural/device workflows are still unverified.

## Before submission

Rerun the paired study and record the team's source and result checks in
[AI_AUDIT.md](AI_AUDIT.md). Use the [team checklist](our_work/FINAL_REPORT.md#completion-and-verification)
for the final presentation, prior deliverable checks, and submission.
