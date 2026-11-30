# IoT AD research progress

Last updated: November 30, 2026.

Maintain the current snapshot below and append substantive work to the history.
This is the canonical record of research progress, separate from the course
[AI audit](../../AI_AUDIT.md). Guidance: [AI handoff](AI_README.md).

## Where we are now

The repository is now grouped by purpose: current reports in `our_work/reports/`,
working notes and secondary commands in `our_work/docs/`, the extraction notebook
in `our_work/notebooks/`, and evidence grouped by experiment under
`our_work/verification/`. The canonical reproduction guide is root
[TEST_COMMANDS.md](../../TEST_COMMANDS.md). Active script/data paths are unchanged.

The MUD entry script now shows the run as named steps: read, check, train,
evaluate and save. Its console output uses packet counts rather than a raw
metrics dictionary. The full report and packet predictions are unchanged.

The active code has two entry points:

- `python -m our_work.scripts.reproduce_mud`: the labeled, two-device MUD
  replication. Saved result: TP 400, FN 0, FP 0, TN 400 on 800 external test
  packets. Its two attack signatures occur in fitting; this is not the full
  published benchmark. Human review is still pending in the existing audit.
- `python -m our_work.scripts.trainandtest`: the IoT-23 traffic-edit study with
  a fixed kNN or Random Forest. Five individual edits and all five combined
  remain available; no labels, inputs or scientific results changed in cleanup.

The unused Govee detector/runner and their three tests have been removed.
Initial setup probes, the device-only testbed runner and superseded slides are
in `archive/`. The current eight tests cover the packet modifier. Both studies
use `scripts/evaluation.py` for metrics. The optional IoT-23 HTML results page
is retained. `original/`, input data and dated verification evidence are intact.

Cleanup verification: MUD and both full IoT-23 reports match their saved JSON
byte for byte; all eight remaining tests pass; original source hashes match.
Existing audit wording was preserved; evidence links follow the moved files.
Changes are staged for three user-controlled commits: cleanup and organization,
MUD reproduction, and updated guides/audit. Local path lists for the three
groups are in `.git/commit-groups/`. No commit or push has been performed.
HEAD is `2051567`; the local branch is one commit behind `origin/main`, verified
against the remote on November 30. That incoming team-audit change has not been
merged into the staged work.

Next: run the three prepared commit commands, then sync the incoming team-audit
change before pushing. Complete actual human review of the new MUD result
before submission. Use the main README and TEST_COMMANDS.md for experiment
commands.

## Earlier snapshots

The following snapshots retain the state and instructions recorded at the time.
Use the current summary above when resuming work.

**November 30 labeled MUD replication completed at its declared scope:** After
the testbed-label limitation was confirmed, Rojan authorized whichever original
paper dataset supports a defensible run. Used MUD, explicitly named in paper
Table III, with official UNSW benign recordings, attack intervals, and
device/attacker metadata. The unchanged authors' kNN trainer now learns class
0 (annotated SYN attack requests) and class 1 (normal publisher recordings).
It fitted 600 rows from an 800-row training pool and scored the separate 800-row
test: TP 400, FN 0, FP 0, TN 400; accuracy, precision, recall and F1 100%.
Normal days and attack episodes are disjoint; source-frame overlap is zero.

This is a **limited original-benchmark replication**, not the exact published
MUD result: two devices, incoming local SYN requests only, capped samples and
a reconstructed split. There are only two attack feature signatures, both seen
in fitting; 567/800 total test signatures occur in fitting. Paper Figure 7's
MUD kNN bar is approximately 91%; our narrower 100% is not a matched benchmark
or an improvement claim. k=1/3/5/7/9 all score 100% on the same sample.

The compact 556 KB data package includes CSVs, selected PCAPs, original publisher
metadata and hashes. All 1,600 rows/labels were checked against selected packet
bytes; repeat runs match result JSON and all test predictions. All 11 existing
tests passed and all 46 original-file hashes remain unchanged. See
[protocol and comparison](../reports/MUD_REPRODUCTION.md) and
[verification](../verification/mud/mud-replication-verification-2026-11-30.json).

Technical run, source/label checks and report are ready for the scoped
reproducibility component. Before submission, a human must rerun/review the
results and label rules and record their actual check in audit entry 41.
Do not mark Rojan or any teammate as having verified this new work yet.
Command: `python -m our_work.scripts.reproduce_mud` in the existing environment.
No raw download or TShark execution is needed for this included-data rerun.
HEAD remains `2051567`; these changes are not staged, committed or pushed.

**November 30 anomaly-verification follow-up:** Checked the public release's
two branches and all 19 commits/47 historical paths; no standalone prepared
label table/classifier artifact was found and there are no releases. The
three-device fit learns IDs 1/2/3 only, so its closed-set kNN has no class-0
anomaly output. Its optional read-only `--probe-anomaly` scored all 23,092
complete TCP rows in supplied `anomaly.pcap`: 4,105/14,624/4,363 predictions
for IDs 1/2/3, and zero class-0 predictions. No anomaly ground truth or accuracy
was invented. This does not measure failure of the unavailable published fit.
The device baseline remains 670/680 (98.53%). See the
[label/release check](../verification/source/author-label-release-check-2026-11-30.json)
and [probe](../verification/testbed/author-anomaly-probe-2026-11-30.json).

The specific blocker to numerical verification of the paper's anomaly score is
the chosen experiment's trusted anomaly/event labels and evaluation definition.
The current report documents that reproduction limit. Next: obtain the original
labeled table (including class 0) or equivalent verified annotations; do not
assign every frame in `anomaly.pcap` class 0 from its name or treat device
accuracy as anomaly accuracy. No new external dataset or detector was added.

**Historical dataset-route correction, now resolved:** Correct the earlier overly broad
framing of MUD as an unrelated replacement: Table III explicitly lists MUD as
one of the paper's original evaluation datasets, and its publisher provides
attack intervals and device/attacker metadata. Using it would permit a labeled
anomaly reconstruction with declared scope/split differences. Because the user
asked to remove the earlier MUD work, asked whether to use that original public
benchmark or remain restricted to the supplied testbed files. No MUD experiment
has been restored or downloaded pending that choice.

**November 30 supplied-author-data reproduction:** Rojan clarified that the
professor did not select seven files; the goal is to reproduce and document a
result using at least one dataset used by the research. We chose the authors'
supplied testbed profiles explicitly referenced by `DeviceProfileTrain.py`:
`PlugTkn.pcap`, `PlugWM.pcap`, and `bulb1.pcap`, with its own IP filters.
No external dataset or downloads were used for the experiment.

The unchanged `original/trainandtest.py` now runs on a compatible CSV prepared
from these files. The manual labels identify the three device profiles (IDs
1/2/3), not normal/anomalous traffic. After dropping incomplete rows, kNN fits
2,037 rows and correctly classifies 670/680 test packets (98.53%, ten errors).
Seeds: NumPy 8 and Python hash 0. A generated validation copy changes only its
hardcoded model filename to the actual saved kNN; all 2,717 predictions match.
All 46 original-file hashes remain unchanged and all 11 existing tests passed.
Repeat runs match scientific results and the packet-prediction CSV exactly.

This is a verified execution of the released device-profile classifier on the
authors' own data, not verification of the paper's anomaly accuracy. Figure 7
plots testbed kNN anomaly identification at approximately 92%; the label task,
sample, and split are not equivalent to our three-profile 98.53% result.
The random packet split shares 165 flows and 508 test feature vectors with
training. Do not claim that a nearby percentage reproduces the paper's figure.
See [methods and limits](../archive/reports/ORIGINAL_TESTBED_REPRODUCTION.md) and
[verification](../verification/testbed/author-testbed-verification-2026-11-30.json).

Current HEAD: `2051567`; this runner, evidence, and documentation are not
committed. Nothing is staged or pushed. Exact next step: review this scoped
result, and establish the paper's original anomaly/event labels and evaluation
definition before claiming its published anomaly score is verified. Human
review of this new run remains pending. Earlier IoT-23 results remain unchanged.

**November 30 source documentation:** The [dataset README](../data/iot23/README.md)
now explains the CTU/Stratosphere IoT-23 source, download mirror, training pool,
1,009-packet held-out test set, label origins, and distinction from the original
paper's datasets and authors' unlabeled recordings. Counts were checked against
the four manifests and all four PCAP hashes match. Documentation only; no new
experiment or human verification was recorded. This update is not committed.


**November 27 verification update:** Devin personally reproduced the historical
first-fit 5-NN experiment (audit entry 13), supplied `cmp` exit code 0 and an
11-test passing output. An agent read-only comparison also confirmed the generated
report matches the archive. This does not establish an independent provenance audit
or Devin’s reproduction of the final two-model study. See the
[verification record](../verification/iot23/devin-entry13-verification-2026-11-27.json).
The audit wording is AI-drafted; Devin’s review of that wording remains pending.

The research experiment and consolidated report are complete for the adapted
packet-classifier scope. The [findings summary](../reports/FINAL_REPORT.md#findings-summary)
now covers original detection counts, all five individual edits, two-edit and
all-five combinations, extraction and source-code findings, integration checks,
and interpretation limits. The main local webpage table shows caught, missed,
false alarms, normal accepted, and accuracy after each edit; its upper card is
the unedited IoT-23 baseline.

- **Original test traffic:** 1,009 packets, including 500 malicious and 509 benign.
  Released-script kNN caught 267, missed 233, and raised 413 false alarms (36.0%).
  Rebuilt forest caught 499, missed one, and raised 238 false alarms (76.3%).
- **Individual edits:** padding changed 320 kNN predictions: 233 fewer malicious
  misses but 87 extra false alarms. RST caused 24 additional forest misses.
  Delay, drop, and duplicate did not change decisions on compared source packets.
- **Combinations:** padding-plus-RST matched padding alone for kNN and RST alone
  for forest on every labeled test packet. All five together left 909 source
  packets in 999 stored frames. kNN caught 450/450 and falsely flagged 450/459;
  forest caught 429/450 and falsely flagged 212/459. Changes were 288 and 20.
- **Methods:** the final models used the same 750 training rows from a seeded
  split of the 1,001-row training pool. The held-out captures were excluded from
  that pool. Combined edit order: delay, padding, RST, dropping, duplication.
  Each surviving source packet is scored once and compared with its own original.
- **Converter and authors' code:** the notebook matched 809 extraction rows;
  `DestinationPort` held the source port in 557 complete rows. The authors'
  unchanged validation script matched our forest on all 1,009 clean and 1,009
  RST packets. Original fitted artifacts and trusted author-trace labels remain
  unavailable; full published results are unreproduced.
- **Verification:** archived six-condition evidence and presentation reports
  match byte for byte. Twelve earlier AI-assisted single-condition reruns match
  those results. Rojan's logs show six individual forest commands and a later
  six-condition batch for both models, plus 11 passing unit tests. This update
  checks the saved evidence; it does not claim a new model experiment or unit run.
- **Human review:** prior Rojan report/results review and notebook/Wireshark checks
  remain recorded, as do other members' actual literature checks. Review of the
  latest consolidated wording and another teammate's independent rerun remain
  pending. No additional approval or personal command execution is inferred.
- **Git:** observed HEAD is `2997eba`, including Jamie’s independent rerun records.
  The November 27 Devin audit/progress update and verification record are not
  committed; generated outputs and existing `.DS_Store` changes are also present.
  No commit or push was performed in this session.

The earlier presentation setup used `.venv-presentation` and Homebrew TShark.
On Devin’s current machine, `.venv-presentation` is absent. His `.venv` reports
Python 3.10.22, Scapy 2.6.1, and scikit-learn 1.2.2; TShark 4.6.9 is at
`/Applications/Wireshark.app/Contents/MacOS/tshark`.
Original source and historical evidence are preserved. Read the
[test commands](../../TEST_COMMANDS.md) and [completion checklist](../reports/FINAL_REPORT.md#completion-and-verification)
for presentation and handoff actions.

## Evidence and what it establishes

| Evidence | Recorded result | Limit |
| --- | --- | --- |
| [Core results](../verification/setup/core/core-results.json) | 32 PASS, 5 CONFIRMED_BLOCKER, 3 NOT_RUN | Includes import/syntax/fixture checks, not paper reproduction |
| [Real capture extraction](../verification/setup/core/tshark-real-capture.log) | 809 extracted records | Establishes parsing, not normal/anomaly labels |
| [Neural results](../verification/setup/neural-results.json) | Legacy imports and tiny fit partly work; one import fails | Complete neural experiments not run |
| [Device import results](../verification/setup/hardware-results.json) | Three package imports/API names pass; lightgovee unresolved | No physical devices tested |
| [Copy manifest](../verification/source/upstream-copy-manifest.json) | 46 original files with SHA-256 hashes and current paths | Baseline provenance, not evidence of full system operation |
| [Dependency report](DEPENDENCY_COMPATIBILITY.md) | Tested versions, known blockers, six archived dependency lists | Only observed platform/version compatibility |
| [Prototype results](../verification/archive/baseline-signature-detector-results.json) | Clean Govee matched; all five controlled variants flagged by the separate prototype | One exact reference; not IoT-AD model performance or attack accuracy |
| [Paired study](../verification/iot23/paired-study-results.json) | 65.4% clean accuracy; 349/509 benign false alarms; zero paired prediction changes | Adapted 5-NN, one malware family and two test captures |
| [Combined study](../verification/iot23/paired-study-with-reference.json) | Same labeled results plus 31/557 RST prediction changes on an author trace | No ground truth on the author trace |
| [Original pipeline audit](../archive/reports/ORIGINAL_PIPELINE_AUDIT.md) | No prepared CSV/model in local or public upstream tree; train/validation expect different models | Does not prove the paper's algorithm is missing; exact released pipeline is not runnable from available artifacts |

The consolidated requirements matched the tested environment in a pip dry run;
`pip check` reported no broken requirements. File reorganization checks verified
all 46 original hashes, source syntax, documentation paths, and Git whitespace.
No new model training or scientific evaluation was performed during documentation
and dependency-file cleanup.

## Milestones

| Milestone | Status | Evidence needed to complete it |
| --- | --- | --- |
| Preserve source, organize project, document dependencies | Setup committed as `8c90a4f` | Manifest and checks; `original/DeviceStateData.py` remains local/untracked because it contains device keys |
| Establish data/label provenance and feature extraction | 809 rows matched the archive; IoT-23 label sources documented | Original trace has no verified labels; the [dataset notes](../data/iot23/README.md) explain the IoT-23 labels |
| Train and evaluate one real-data baseline | Ran a fresh 5-NN fit on two IoT-23 captures and held out two others | Exact author fit is unavailable; adaptation scope is documented |
| Implement and verify controlled PCAP disturbances | Modifier tests passed; separate prototype flags all five Govee changes | Controlled exact-reference demo only; not the authors' detector or an attack-accuracy result |
| Separate detector demo | One-command prototype flags five known changes; the current suite has 11 passing tests | Exact-reference demonstration only; no normal variability/false-alarm study or IoT-AD reproduction |
| Compare clean and disturbed held-out captures | Five individual edits and all-five combination completed for both models | Saved evidence, Rojan's individual forest and both-model batch runs; AI-assisted comparisons recorded separately |
| Evaluate an improvement, if adopted | Deferred; outside the main proposal experiment | Consider only after the fixed-detector traffic study and a team scope decision |
| Final research report and demonstration | Research code, data, six-condition results, report and webpage complete for adapted scope | Rojan's output review recorded; presentation refresh, commit/push and submission remain |

## Exact next step

For Devin’s current audit task: review the updated entry 13, member row, and
verification record. To extend the sign-off beyond result reproduction, next
inspect the documented label provenance, source-capture split, and packet pairing;
do not mark that review complete based on passing tests alone.


Have Rojan review the latest consolidated findings wording. Then have another
teammate review/reproduce the final condition reruns and record
their actual verification in the audit. Use the final six-condition results
to refresh and rehearse the presentation. Review the Git diff, then let the user choose the final commit and push. Confirm
proposal and Quanta submission, final repository submission, and peer feedback.
The experimental comparison is complete for the documented adapted scope.
[Final report and checklist](../reports/FINAL_REPORT.md#completion-and-verification) ·
[AI audit](../../AI_AUDIT.md#log)

## Decisions and corrections

- Latest October 18 clarification, grounded in the user's pasted Task 3 proposal:
  investigate how traffic disturbances affect existing IoT-AD. Compare original
  and modified PCAP copies through the same fixed trained detector and pipeline.
- Correction: the AI expanded scope by presenting a new timing detector as the
  main goal. That suggestion is deferred and optional after the proposed study.
  Improvement is not guaranteed or required; verified no-effect/worse results count.
- The selected reference is IoT-AD. Other papers are background, not extra systems
  to benchmark. Verify scholarly lineage separately; related/newer does not prove
  a paper cites and builds on IoT-AD.
- Verify Scapy edits on controlled samples and in Wireshark; verify the selected
  baseline before interpreting disturbed results. Human AI verification remains
  pending until actually performed and recorded.

- October 18 scope clarification: after discussing physical devices, the user
  clarified the goal is a research study with a possible improvement; offline
  Scapy experiments fit that goal. Hardware remains optional.
- Timing perturbation and robustness are already studied in newer work. Do not
  claim general novelty based on the age of IoT-AD or on using Scapy.

- Work in this team repository; leave the separate authors' checkout unchanged.
  Preserve `original/`; put our new work in `our_work/`.
- Use one root `requirements.txt`. Keep optional/historical environments in the
  dependency report instead of additional install files.
- Use recorded traffic; no physical IoT devices are required for the proposal.
- Correction to earlier broad wording: absent generated CSVs/models and mismatched
  scripts are reproducibility/setup gaps. They do not prove that the paper's core
  algorithm is missing or its claims are false.
- The missing `lightgovee` module affects live Govee collection. It is not a blocker
  for offline PCAP processing. Its repository issue remains a source to recheck.
- The paper includes event duration and direction. A timing-feature addition to
  the released three-feature scripts must not be presented as an idea absent
  from the paper or as a proven improvement.
- Compatibility success on synthetic fixtures is not real anomaly-detection
  success. Normal delayed traffic does not automatically become an attack label.

## Session history

Earlier entries preserve proposals as discussed at the time. The current snapshot
and latest scope correction supersede earlier next-step recommendations.

### November 1 2026 paper review and modifier smoke test

- Paper review: the accepted preprint describes event-level signatures including
  ports, packet lengths, TCP flags, event duration, and packet direction, and
  evaluates four model families. The inspected released packet scripts select
  only destination port, length, and TCP flags. Documented this distinction in
  `SCAPY_RESEARCH_OPTIONS.md`; the current repo path must not be called a full
  reproduction without evidence.
- User ran six tests with Scapy 2.6.1; all passed. User generated five separate
  variants from the 207-packet Govee profile PCAP. Counts: delay 207; length 207
  (205 changed, 2 skipped); drop 187; duplicate 227; TCP flags 207 (162 changed,
  45 skipped). Manifest hashes/counts and selected output field changes were
  subsequently checked. Wireshark review and detector inference were not run.
- Scope decision: downloaded MUD annotation files were removed at the user's
  request; Govee is only an unlabeled smoke-test capture here.
- No baseline, anomaly metrics, or scientific comparison exists yet. Human
  execution-flow teach-back has not been assessed.
- Commit: not committed. Existing local branch had two commits ahead of remote;
  edits were already present, so preserve them and do not rewrite history.
- Exact next step: inspect the original preprocessing and label/training path for
  one small capture; document labels, prediction unit, feature path, and model
  mismatch; then select a reproducible baseline task supported by available data.

### November 1 2026 paired disturbance checks and MUD metadata

- Added `our_work/scripts/verify_disturbances.py` to compare each generated PCAP
  with the clean source, without reading the modifier manifests as detector labels.
- Checks all passed on the 207-packet Govee source: delay +100 ms per gap within
  0.00000019 s maximum error; 205 packets lengthened by one byte; 20 selected
  packets removed; 20 selected packets duplicated; all 162 TCP flags set to R
  while 45 non-TCP packets stayed unchanged. Saved the report in
  `our_work/verification/archive/pcap-disturbance-verification.json`.
- Reran `python -m unittest discover -s our_work/tests -v`; all 6 tests passed.
  Scapy printed macOS BPF/MAC-resolution warnings in the synthetic integration
  test; output completed and the test suite returned `OK`.
- These are known-change integrity checks, not IoT-AD predictions or attack
  detection. No model or true anomaly metric was used.
- Downloaded public MUD `annotations.zip` and `attackinfo.xlsx` to
  `our_work/data/mud/`; wrote their provenance and limits in the folder README.
  The matching MUD daily PCAPs are not present. Official page sizes checked:
  18-06-02 attack/benign PCAP is 3,527,507,852 bytes; 18-10-14 benign PCAP is
  1,285,881,560 bytes. Neither full capture was downloaded.
- Commit: not committed; existing local changes and two-ahead branch preserved.
- Exact next step: inspect the MUD metadata-to-PCAP mapping and the original
  preprocessing/model path; select a small labeled capture segment, then build
  a fixed baseline that can process both source and disturbed files.

### November 1 2026 removal of unused MUD metadata

- At the user's request, removed `our_work/data/mud/annotations.zip`,
  `attackinfo.xlsx`, and the folder README. They were not used by the Govee
  demo, and the matching MUD PCAP was not present.
- Updated `AI_README.md`, `our_work/README.md`, `RESEARCH_PROGRESS.md`, and
  `SCAPY_RESEARCH_OPTIONS.md` to distinguish the current file set from historical
  downloads. The prior history above remains accurate for its date.
- The current demo inputs and outputs were not changed by this cleanup.
- Commit: not committed. The authors' `original/` directory was not modified.
- Exact next step: reacquire MUD metadata only if the team chooses MUD and has
  identified a manageable matching PCAP.

### November 1 2026 separate reference-signature detector

- Added `our_work/scripts/baseline_signature_detector.py` under `our_work/`. It
  compares a test PCAP with one clean reference using packet count/order, packet
  lengths, TCP flags, directions, and inter-packet timing. It is a small
  reference-signature prototype, not the authors' full trained IoT-AD system.
- Ran it on the clean Govee capture and all five derivatives. The clean capture
  matched; delay, length, removal, duplication, and TCP-flag variants each
  triggered the corresponding feature alert. Results are saved in
  `our_work/verification/archive/baseline-signature-detector-results.json`.
- Added tests for clean-reference behavior and all five known edits.
  `python -m unittest discover -s our_work/tests -v` passed all 8 tests. Existing
  Scapy BPF/MAC-resolution warnings appeared in the synthetic integration test;
  the suite completed successfully.
- Limitation: each variant comes from the exact reference file used by the
  detector. This proves detection of those controlled differences, not unknown
  attacks or false-alarm performance on ordinary traffic. No MUD PCAP or
  published detector model was used.
- Commit: not committed. No original source was changed.
- Exact next step: test the prototype against separate clean captures to measure
  false alerts, and separately resolve the original IoT-AD data/model pipeline.

### November 1 2026 one-command demo runner

- Added `our_work/scripts/run_demo.py` to generate the five controlled variants,
  compare each against the supplied clean reference, check the expected alerts,
  and save one JSON report. Added an integration test for the full command flow.
- Ran `.venv/bin/python -m our_work.scripts.run_demo --overwrite` on the bundled
  Govee PCAP. Clean reference matched; delay, length, removal, duplication, and
  TCP-flag variants all raised their expected alerts. Saved
  `our_work/verification/archive/demo-results.json`.
- Reran `python -m unittest discover -s our_work/tests -v`; all 9 tests passed.
  `git diff --check` passed. The demo's exact-reference and synthetic-label limits
  are stated in its output and README.
- This makes the small prototype easier to demonstrate; it does not run the
  authors' full IoT-AD detector or establish accuracy on real attacks.
- Commit: not committed; no original source was changed.
- Exact next step: run the prototype against independent clean captures to
  measure false alerts, and continue resolving the authors' baseline pipeline.

### October 17 2026 setup and source review

- Inspected the provided proposal/rubric, paper accepted preprint, and released
  source. Established the offline traffic-disturbance scope.
- Tested the core, legacy neural, and optional device packages in separate
  temporary environments. Saved observed results under `verification/`.
- Imported 46 author files, preserved their hashes, and separated them into
  `original/`. Organized team additions under `our_work/`.
- Consolidated six dependency files into the single root `requirements.txt`;
  archived the exact earlier contents and hashes in the dependency report.
- Checks: 32 successful core checks with known blockers/skips; real PCAP extraction;
  fixture runs; partial neural/device probes; source-copy hashes; pip dry run and
  `pip check`; documentation links and `git diff --check`.
- Outcome: setup evidence exists; no real-data baseline, disturbance generator,
  or scientific comparison has been completed.
- Learner understanding: not assessed by execution-flow teach-back.
- Commit: **not committed**; observed base `799178d`.
- Next: inspect preprocessing and label provenance for one real capture preview.

### October 17 2026 AI handoff documentation

- Added root `AGENTS.md` and `AI_README.md`, plus this research progress log.
- Linked AI startup guidance and progress from the root and team-work READMEs.
- Established which document holds stable context, current state, environment
  history, and course audit information, and when future assistants update each.
- Documentation checks: local links, expected file paths, Markdown fences, and
  recorded evidence counts validated; no application tests rerun for these docs.
- No application logic changed; no new research result or human verification claimed.
- Commit: **not committed**.
- Next: follow the exact next step above; start with data/label inspection.

### October 18 2026 Scapy improvement review

- Reviewed the accepted IoT-AD preprint, current preprocessing/training/validation
  source, Scapy documentation, and 2025/2026 robustness/timing preprints.
- Added [Scapy research options](../archive/notes/SCAPY_RESEARCH_OPTIONS.md), with source evidence,
  a candidate timing detector, controls, synthetic-label limits, and a fair test plan.
- Confirmed selectors in `trainandtest.py:67` and `validation.py:54` omit time;
  `preprocess.py:10` exports timestamps. No experiment was run this session.
- Proposed improvement remains unadopted and untested. Literature search is focused,
  not exhaustive; preprint findings are not team-reproduced results.
- Updated this snapshot to distinguish the committed setup from new local notes
  and the deliberately excluded device collection script.
- Checks: Git status/log and source reads; note links, Markdown structure, source
  selector assertions, and `git diff --check`. No application tests or model fitting.
- Learner understanding: Scapy discussed; no execution-flow teach-back assessed.
- Commit: research notes **not committed**; current HEAD `8c90a4f`.
- Next: inspect one capture and its label provenance, explain a small Scapy preview,
  and establish independent recordings before implementing the candidate detector.

### October 18 2026 alignment with the actual Task 3 proposal

- User pasted the proposal: modify PCAP traffic using a Python script, compare
  original/disturbed data through the same IoT-AD process, and verify using small
  samples and Wireshark. Scapy is the selected implementation tool for that script.
- Corrected the earlier AI scope expansion: adding a timing detector is optional
  later, not the main goal. Other systems are not experimental comparators.
- Updated README.md, AGENTS.md, AI_README.md, our_work/README.md, this log,
  SCAPY_RESEARCH_OPTIONS.md, and AI_AUDIT.md. Preserved earlier dated history;
  recorded scope drift as an overclaim without inventing human verification.
- Checks: documentation links/fences/whitespace and current-scope assertions;
  scoped `git diff --check` and diff review. No application tests or experiments
  were run, and no original source, data, dependencies, or models were changed.
- Learner understanding: proposal clarified directly by the user; no execution-flow
  teach-back performed.
- Commit: **not committed**; current HEAD `8c90a4f`. No push performed.
- Exact next step: inspect one capture and the existing preprocessing/label logic,
  establish a consistent baseline task/model path, then build the small Scapy
  control and one defined disturbance. Do not implement a new detector yet.

### October 31 2026 five-option Scapy PCAP modifier

- Goal and decision: implement the five user-selected offline traffic changes as
  separate options, each starting from the same source capture; keep the IoT-AD
  detector fixed and original recordings untouched.
- Files changed: `our_work/scripts/pcap_modifier.py`, package marker files,
  `our_work/tests/test_pcap_modifier.py`, root and work READMEs, this progress
  note, `.gitignore`, and `AI_AUDIT.md`.
- Implemented: incremental inter-packet delay; append hex bytes to IP/TCP or
  IP/UDP payloads; remove every Nth packet; duplicate every Nth packet; set TCP
  flag letters. Writes separate PCAPs and JSON manifests with source/output
  SHA-256, settings, counts, and selected indices. Refuses to overwrite outputs
  without `--overwrite`.
- Checks: Python syntax compilation passed. The unit-test command was attempted
  but stopped before test execution with `ModuleNotFoundError: No module named
  'scapy'` in the active Python 3.9 interpreter. PCAP round-trip, Wireshark
  inspection, and supplied-capture runs were not completed. No detector baseline
  or research result is claimed.
- Learner understanding: not assessed; user requested an implementation to test.
- Applied: code, tests, and documentation are now in the team checkout under
  `our_work/`; `original/` was left untouched. No commit or push was made.
- Exact next step: use the team's Python 3.10 environment with pinned
  requirements, run unit tests, inspect one generated capture in Wireshark,
  and review its manifest before using the detector.

### November 1 2026 original pipeline artifact audit

- Inspected `preprocess.py`, `DeviceProfileTrain.py`, `trainandtest.py`, and
  `validation.py`, searched local project files for CSV/model artifacts, checked
  the authors' public GitHub `main` tree, and read the accepted paper's dataset
  description.
- Confirmed: no prepared `pptp.csv` or saved `.pkl` model is present in the public
  repo or local `original/`/`our_work/` tree. `trainandtest.py` reads `pptp.csv`,
  fits kNN, and saves `KNeighbor_profilesMonIoT.pkl`; `validation.py` reads
  `pptp.csv` and loads `RandomForest_profiles_pingpong.pkl`. `DeviceProfileTrain.py`
  uses interactive manual labels and saves a third naming pattern. `preprocess.py`
  includes a hardcoded Windows path.
- The author's capture named `anomaly.pcap` has no separate annotation or
  documented packet labels in the repository. We will not infer research labels
  from that filename alone.
- No changes were made to `original/`. No model or accuracy result was
  fabricated. The existing demo remains the separate one-reference prototype;
  it flags deliberate edits but is not the authors' trained model.
- Attempted to install the pinned `requirements.txt` into `.venv` to probe an ML
  training path; pip stalled while importing and was interrupted. Scapy 2.6.1
  remains available; scikit-learn and NumPy are still absent from that venv.
- Evidence: [original pipeline audit](../archive/reports/ORIGINAL_PIPELINE_AUDIT.md),
  `our_work/verification/archive/demo-results.json`, and the upstream repository linked
  from the audit. Commit: not committed.
- Exact next step: recover documented labeled inputs and the matching trained
  model, or obtain team/instructor agreement to present the current prototype as
  an adjusted demo rather than the original-detector comparison.

### November 1 2026 commit-readiness and literature check

- Updated the root and work READMEs to summarize the current five-change demo,
  install/run commands, code limits, evidence, and remaining original-detector
  work. Added the verified PingPong-to-IoT-AD prior-work connection and recorded
  a 2026 paper that cites IoT-AD as a lead only; accessible evidence does not
  establish that the later method builds on IoT-AD's findings. The rubric's
  contemporary lineage requirement remains open pending full-text/team review.
- Re-ran `.venv/bin/python -m our_work.scripts.run_demo --overwrite` on the
  bundled 207-packet Govee reference. The clean reference produced no alert and
  the five intentional changes produced the expected prototype alerts. The
  report is `our_work/verification/archive/demo-results.json`. This does not test the
  authors' model or establish attack-detection accuracy.
- Re-ran `.venv/bin/python -m unittest discover -s our_work/tests -v`: all 9
  tests passed. Scapy printed macOS BPF/MAC-resolution warnings in test fixtures;
  they did not fail the tests. `git diff --check` passed.
- Commit: not committed. The branch remains two commits ahead of `origin/main`
  with project changes uncommitted. `original/DeviceStateData.py` remains
  untracked/excluded because it contains device keys; do not add it.
- Team member review of AI outputs, full author-detector baseline, trustworthy
  labels, ordinary-traffic false-alert analysis, and the verified contemporary
  lineage connection remain open.
- Exact next step: have the team review these scoped claims and confirm whether
  the clearly labeled prototype demo is acceptable given the unavailable
  author-model inputs; then choose and document one contemporary paper whose
  full text demonstrably builds on IoT-AD.

### November 7 2026 adapted PCAP extraction notebook

- Adapted the supplied TShark notebook as [pcap_extraction.ipynb](../notebooks/pcap_extraction.ipynb).
  It reads one PCAP and exports the six fields in the released preprocessor's
  order. It skips the supplied notebook's device-IP grouping and label assignment.
  The attached notebook and the authors' files were left untouched.
- Executed the adapted notebook in Jupyter with TShark 4.6.9 from a read-only
  Wireshark image. The 809 packet rows from `10action1.pcap` matched the
  [archived TShark output](../verification/setup/core/tshark-real-capture.log) row for
  row after excluding the log footer. The source PCAP matched its Git blob.
- 557 rows had all three selected features. In all 557, the released
  `DestinationPort` column matched the actual TCP source port and differed
  from the actual destination port. For one packet, frame length was 55 bytes,
  IP length was 41 bytes, source port was 36929, destination port was 443, and
  TCP flags were `0x0010`. The notebook preserves the released values.
- Output: `our_work/outputs/pcap_extraction/10action1.csv` (generated locally,
  ignored by Git). SHA-256:
  `f59177dc763116c83099781217d2433e860a0e8501c36a30a55eb1ef610a311f`.
  No training labels were inferred. No model was trained or evaluated.
- Human verification and teach-back pending. Commit: not committed (base
  `7e0bef3`).
- Exact next step: verify labels for one candidate training capture or obtain
  documented prepared data and model before assembling the baseline.

## Template for future substantive entries

```text
### Date and short work description
- Goal and decision:
- Files changed or research sources inspected:
- What the learner explained or predicted, if assessed:
- Commands/checks actually run and observed results:
- Evidence paths and any labels/metrics/split/seeds used:
- What remains uncertain or failed:
- Commit hash, or not committed:
- Exact next manageable step:
```

Keep the snapshot and milestone statuses consistent with evidence when appending
an entry. Record relied-on AI contributions separately in the root AI audit;
never mark a teammate's verification complete without that person's actual check.

### 2026-11-07 · Paired study and final demo preparation (not committed)

- Added `prepare_iot23.py`, `trainandtest.py`, four excerpts with matching
  manifests, the final report and saved results. A capture split and inherited
  flow/capture labels keep test traffic separate and avoid fabricated labels.
- A first run found the appended byte did not increase TShark's `frame.len`.
  Fixed the stored wire length, added a save/reload regression, and checked each
  edited field and timestamp in the runner. The corrected study changed the
  length feature for all 1,009 test frames under padding. Example (21-1):
  frame 1 grew from 102 to 103 bytes; the first gap rose from 4.981 ms
  to 104.981 ms in the separate delay condition.
- `python -m our_work.scripts.trainandtest --output-dir <fresh-dir>` produced
  160 TN, 349 FP, 0 FN and 500 TP on clean test packets; none of the five edits
  changed a paired prediction. See [saved JSON](../verification/iot23/paired-study-results.json).
- Repeated from a fresh export of team HEAD with the intended additions.
  `pip check` and all 10 unit tests passed; `cmp` matched the saved JSON
  byte for byte. Generated all demo outputs without downloading the full data.
  The separate 207-frame Govee smoke demo again flagged all five changes.
- Built a seven-slide PowerPoint for Tasks 4–6, with sources in speaker notes;
  rendered and visually checked the exported file.
- Found a 2025 preprint that cites IoT-AD as reference 39 and uses its actual
  traces as inputs to a new evaluation. Linked evidence in the project README.
- Ran the same fitted classifier on the authors' unlabeled `10action1.pcap`.
  Of 557 complete rows, 31 predictions flipped under the TCP RST rewrite
  and none changed under the other edits. [Saved combined report](../verification/iot23/paired-study-with-reference.json).
  The original trace has no verified ground truth, so no accuracy was scored.
- No author files changed. Exact upstream fit/recovery remain unavailable;
  human rubric actions and submission remain open.

### 2026-11-07 · Explained the final research in plain language (not committed)

- Put the question, method, results, and two important mistakes together in the
  [final report](../reports/FINAL_REPORT.md). Updated the project guides and marked the
  older experiment plan as historical so it no longer reads like unfinished work.
- Rewrote all [AI audit](../../AI_AUDIT.md) entries without removing their history,
  fixed the table, and added an entry for the documentation pass. The user's
  scope correction and Codex's wire-length check are credited separately.
  Human sign-off is still pending.
- Checked the reported numbers against the two saved JSON files and checked
  local documentation links. No new experiment was run for this writing pass.
- Next: have a teammate run the command in the final report, inspect the two
  example captures, and record their actual checks in the audit.

### 2026-11-07 · Recorded the finding for each traffic edit (not committed)

- Updated the final report, README, and AI audit. The five edits were
  separate tests of one benign-or-malicious classifier.
- Compared the labeled-only and combined JSON, then checked frame counts,
  changes in model inputs and predictions, and the 65.3% paired drop score.
  The individual findings describe the saved run.
- Next step is the teammate rerun and sign-off described above.

### 2026-11-07 · Tried the released trainer and validator with compatible inputs

- Added two optional model choices to the existing paired runner. The original
  training script fit kNN from a temporary IoT-23 CSV. The rebuilt forest used
  the same 750 training rows and flag encoding. The original authors’ files
  were used directly for the kNN fit and validation check.
- The kNN fit changed 320 predictions under padding. The rebuilt forest
  changed 24 under RST. The authors’ original validator reproduced all 1,009
  clean predictions and all 1,009 RST predictions of the rebuilt forest.
  [Saved results and source links](../reports/FINAL_REPORT.md#follow-up-with-the-authors-scripts).
- The original fitted forest and prepared CSV are still unavailable. The
  experiment uses new fits and the authors’ released packet fields.
- Work is local and uncommitted. The next step is teammate verification of
  the follow-up results and the documentation.

### 2026-11-07 · Tested padding and TCP reset together

- Added the optional `--include-combined-edit` condition to the paired runner.
  Scapy adds a byte before setting the TCP flags. TShark checks both fields
  in the saved output and the runner compares the same packet across conditions.
- On the labeled test, the combined edit matched padding alone for kNN
  (320 changed predictions) and reset alone for Random Forest (24 changed
  predictions). On the unlabeled author capture, both matched reset alone
  (37 kNN and 51 forest changes). The five original conditions matched the
  previous reports. [Combined evidence](../reports/FINAL_REPORT.md#what-happened-when-we-combined-two-edits).
- This run tested one specific pair at the original settings. The changes
  are local and uncommitted. Teammate verification is pending.

### 2026-11-07 · Consolidated the findings and checked the saved captures

- Updated the final report with all three clean results, the five individual
  edits, the combined condition, and two concrete examples.
- Rescored 1,009 labeled and 557 unlabeled TCP frames per model directly from
  the saved captures. Checked both lengths, flags, and packet identity fields.
  The relevant single edit matched the combined decisions on every frame.
  [Packet audit evidence](../verification/iot23/combined-edit-packet-audit.json).
- Added AI audit row 26. The next step is for a teammate to reproduce the
  combined run and inspect Torii frames 12 and 50. The update is uncommitted.

### 2026-11-07 · Put the results in reading order

- Moved the training details into the methods, gathered the single-edit
  results into one table, and worked the packet examples into the combined
  result. The demo commands now follow the findings.
- Kept the existing audit entries and moved the Wireshark steps into the
  teammate review instructions. Checked the report against the saved results.
- The edits are local and uncommitted. Next, rerun the demo and record teammate
  verification.

### 2026-11-07 · Credited the checks Rojan performed

- Updated audit entries 2 and 3 from the recorded proposal review and modifier
  run. Entry 2 still records the AI claim as incorrect. Entry 3 records the six
  passing tests and the five capture variants Rojan generated.
- Checked the audit rows against the session history and verified the Markdown
  and Git whitespace. The audit update is uncommitted.
- Next, record who personally verified the remaining demo and research results
  and what they observed.

### 2026-11-07 · Recorded Rojan’s notebook and Wireshark checks

- Rojan confirmed that he reviewed the notebook output and completed the
  combined-edit capture check in Wireshark. Recorded both in the audit and
  marked the visual check complete in the report.
- The combined prediction comparison remains pending for human sign-off.
  The recorded evidence still credits Codex for the automated checks.
- The documentation update is uncommitted. Next, rerun the demo and compare
  its predictions against the saved results.

### 2026-11-11 · Devin's verification

- Devin Suskic ran all 10 unit tests successfully.
- Codex confirmed `outputs/paired_study/devin-baseline-1/results.json` matched
  `verification/paired-study-with-reference.json` exactly using `cmp` (exit 0).
- Next: Devin confirms his baseline comparison; follow-up model checks remain.
  Updated this log; not committed.
  
### 2026-11-18 · Raj's research verification

- Reviewed the PingPong (2020) research paper.
- Confirmed that PingPong uses packet-level signatures to identify smart-home device events.
- Confirmed that IoT-AD cites PingPong and uses its dataset in evaluation.
- Documented the relationship between the two studies.

### 2026-11-18 · Raj's Research Verification
- Checked Quasim's (2026) paper, "Dynamic anomaly detection in IoT environments: a multi-model machine learning approach."
- Confirmed that Quasim cites IoT-AD as reference #13, but direct reuse of IoT-AD's dataset or model was not established.
- Reviewed Worae and Mastorakis (2025), "Hiding in Plain Sight: An IoT Traffic Camouflage Framework for Enhanced Privacy."
- Confirmed that Section V uses IoT-AD traffic data for experiments with original and obfuscated network traffic.
- Verified that the later study reused IoT-AD data for privacy research, not its original anomaly detection model.

### November 22 2026 local presentation results page

- Rojan ran all 10 automated tests successfully, then reran the released-script
  kNN and rebuilt Random Forest with `--include-combined-edit`. His pasted
  terminal output showed 320 kNN changes under padding and the combined edit,
  and 24 forest changes under reset and the combined edit.
- Codex compared the two generated `presentation-*/results.json` reports with
  `verification/combined-edit-author-knn.json` and
  `verification/combined-edit-author-random-forest.json`. Every field present
  in the new reports matched. The optional unlabeled capture was not rerun.
- Added `our_work/presentation/local_results.html`. It reads the generated
  reports over a loopback HTTP server, shows clean and paired detection counts,
  and supports model switching, condition selection, reload, and raw JSON.
  Dropped-packet comparisons use the surviving set. Duplicates are scored once
  per source packet. Prediction changes and malicious detections have distinct
  labels. Missing/invalid reports display errors instead of example values.
- Updated README run instructions and ignored the presentation environment and
  the two generated output directories. No original source or model was changed.
- Verification: JavaScript syntax and both real-report validation checks passed;
  impossible prediction counts were rejected. In Chrome, checked both models,
  padding and combined kNN results (320 changes), reset and combined forest
  results (24 changes, misses 1 to 25), the 909-packet drop comparison, and
  manual reload. Desktop layout was inspected. Human page review pending.
- Commit: not committed.
- Exact next step: review the page with the team and rehearse the presentation.

### November 22 2026 individual tests and all five edits combined

- User clarified the requested experiment as five independent traffic edits and
  one condition applying all five together, with detection counts for each.
- Added `--test`, `--delay-ms`, and `--test-capture` to the existing paired runner.
  Its default five-test behavior remains. Single-condition output gives caught,
  missed, false-alarm, and changed-prediction counts. Individual 100 ms and
  1,000 ms delay checks on `21-1` each caught 499/500 malicious packets, missed
  one, raised zero false alarms, and changed zero predictions. These checks
  recreate the edited capture from the source before evaluating it.
- Added `combined-all` to the modifier and `--include-combined-all` to the
  runner. Chosen order: delay, padding, RST, drop every tenth frame, then duplicate
  every tenth surviving frame. Per-frame original IDs preserve paired labels
  after both dropping and duplication. Each surviving source packet is scored once.
- Saved six-condition reports as `verification/all-five-author-knn.json` and
  `verification/all-five-author-random-forest.json`. All five original conditions
  matched prior saved results for both models. The earlier full forest run,
  including padding plus reset, also matched its original JSON exactly.
- Combined-all retained 909 unique source packets (450 malicious, 459 benign)
  in 999 stored frames. kNN changed 288 predictions, catching 450/450 malicious
  packets with 450/459 false alarms. Forest changed 20 predictions, catching
  429/450 with 212/459 false alarms. Each paired baseline uses the same survivors.
- Checks: all 11 unit tests passed. The new regression checks saved lengths,
  timestamps, flags, duplicates, and source IDs. Independent reconstruction of
  surviving IDs matched both combined captures. All model runs were agent-run.
  Chrome checks confirmed all six conditions, the combined detection counts for
  both models, and Reload results. The final default forest run matched the
  prior saved JSON exactly. Invalid delay values and conflicting flags were
  rejected before execution. JavaScript syntax and Git whitespace checks passed.
- Updated README, final report, and AI audit. Original author files were preserved.
- Commit: not committed. Team review of the new experiment is pending.
- Exact next step: review the six conditions on the webpage and rehearse their
  detection counts, then decide what to commit and present.

### November 22 2026 final report and confirmed human output review

- Rojan requested final integration and explicitly confirmed his verification
  of the reported findings. Recorded that review in AI audit entries 27 and 28.
  His individual model runs and earlier checks remain distinct from the new
  six-condition runs performed by Codex. No independent human all-five rerun
  or full code audit was inferred.
- Reopened the filled proposal and final-project rubric from Downloads. Task 3
  proposed original recordings and the existing IoT-AD process. The report now
  explicitly explains the missing fitted artifacts and the labeled IoT-23/new-fit
  adaptation. Research completion is scoped to the implemented study.
- Added detection tables generated from the two six-condition JSON reports,
  aligned the opening summary and reproduction commands, and updated the
  research handoff, work guide, experiment plan, and completion checklist.
- Marked the reported research and Rojan's scoped output review complete.
  Earlier baseline slides need final-result updates/rehearsal. No new claim
  of proposal/Quanta submission, presentation delivery, Git push, or peer
  feedback completion was made. Source-only historical audit rows remain scoped.
- No model retraining or new measurements were needed for this documentation
  update. Numerical, evidence-link, Markdown, and Git whitespace checks were
  performed before handoff. Original author files were unchanged.
- Commit: not committed.
- Exact next step: review the final report and prepare the final presentation
  and repository submission using the completion checklist.

### November 22 2026 final reading confirmation and independent condition reruns

- Rojan explicitly confirmed that he read everything and requested verification
  credit for the updated report wording. Completed his reading/review status in
  audit entry 29 and updated the final report checklist. This records his
  confirmation rather than an inferred read or an unperformed command.
- At his request, Codex independently invoked each of the five individual
  conditions and the all-five combination for both models, using the saved
  `--test` CLI. All 12 commands succeeded and generated only their selected
  condition. All condition results, clean baselines, design fields, and input
  metadata matched the archived six-condition reports exactly. The 11 unit
  tests also passed.
- Saved commands and full per-condition reports in
  `verification/independent-tests-author-knn.json` and
  `verification/independent-tests-author-random-forest.json`, with corresponding
  execution logs and `verification/final-review-unit-tests.log`.
- Added a member verification table to the AI audit. Preserved Aiden's paper
  checks, Raj's literature checks, and Devin's partially checked idea appendix.
  Left source-only claims and an additional teammate's final rerun verification
  pending. No other member's new approval or execution was invented.
- The repeated results did not alter the research findings. Updated the report,
  README, handoff, work guide, and plan with the current reading/review status.
- Commit: not committed. Exact next step: additional teammate verification,
  final presentation preparation, and user-controlled commit/push/submission.

### November 22 2026 student voice and command reference

- Rojan requested student-centered audit wording, his verification credit in
  entries 28–30, and one page of test commands. Rewrote those entries to credit
  his direction, confirmed reading, and results review with AI assistance.
  Recorded the automated execution accurately. No manual execution of the
  automated reruns was attributed to a student.
- Reduced repeated tool-brand names in the current audit and report, retaining
  the tool in the audit's tools list. Original evidence JSON and logs were left
  unchanged, as were other members' recorded verification and pending checks.
- Added `TEST_COMMANDS.md` with a reusable shell function, five separate
  test commands, all-five combination, 100 ms/one-second delay settings, raw
  modification, saved-result comparison, unit tests, and local page startup.
- Checked the shell blocks and executed the guide's delay example. No model
  algorithm or established research measurement changed.
- The earlier study update is in commit `9bbf7d8`. This documentation update is
  not committed. Next step: read the command page, use it for a personal demo
  run if needed, and let another teammate record independent verification.

### November 22 2026 Rojan personally runs six forest tests

- Rojan supplied terminal output showing setup of the command-page helper and
  personal execution of the five separate forest tests and the all-five test.
- Compared all six generated manual reports with the archived forest report.
  Every condition, clean baseline, input manifest, and design field matched.
- Delay, padding, and duplication caught 499/500 malicious packets, missed one,
  and raised 238 false alarms. Drop caught 449/450, missed one, and raised 212
  false alarms. RST caught 475/500, missed 25, and raised 238 false alarms.
  Combined-all caught 429/450, missed 21, and raised 212 false alarms. Counts
  for dropping/combined use the surviving source set.
- Saved the actual terminal text and a compact comparison record in verification.
  Updated audit entries 28, 30, and 31 with the supported personal-run scope.
  The separate kNN helper-loop execution and other members' new verification
  remain unconfirmed. No model logic or scientific result changed.
- Commit: not committed. Next step: run the separate kNN helper loop if personal
  verification of both models is desired, then complete teammate review and
  user-controlled commit/push.


### November 22 2026 detection counts on the main results table

- Rojan requested counts of packets caught, missed, and false alarms beside
  each test type instead of the technical change-count table. Updated
  `presentation/local_results.html` to display the after-edit confusion counts
  and accuracy for all six conditions with either model. The original baseline
  now includes missed packets; selected tests retain paired before/after counts.
- Retained input and prediction changes under a collapsed technical section.
  Clarified that detection refers to dataset-labeled malicious traffic, not
  identification of the edit type. Duplicate copies are still scored once and
  dropping uses surviving source packets. Scientific results were unchanged.
- AI-assisted Chrome checks showed all six rows for both models, counts matching
  each saved report, working model switching, combined-test selection, and reload.
  Updated the root README and AI audit. Human review of this page revision is
  pending. No new experiment or human verification was claimed.
- Commit: not committed. Exact next step: Rojan reviews the revised local page;
  continue teammate verification and final presentation/submission preparation.


### November 22 2026 consolidated research findings and completion record

- Rojan requested a complete update of the research findings and summary. Added
  a ten-point findings summary and plain-language presentation statement to
  `FINAL_REPORT.md`. Expanded the original and six-condition tables to include
  missed malicious and correctly accepted normal packets. Explained baseline
  errors, the 233 corrected misses/87 extra false alarms under padding, the
  forest's 24 extra RST misses, and matched surviving-set comparisons.
- Consolidated the converter/source-port finding, original validation matching,
  unlabeled author-trace sensitivity, two-edit equivalence, all-five results,
  first-fit differences, label provenance, and study limitations. Unchanged
  predictions are not edit recognition; missing original data is not the reason
  we can measure false alarms on labeled replacement data. No new algorithm,
  original-paper reproduction, universal vulnerability, or tuning benefit claimed.
- Preserved the user's later both-model terminal text in
  `verification/rojan-both-models-rerun-2026-11-22.log`. Both current presentation
  reports match the archived six-condition JSON byte for byte. The new
  verification JSON records that comparison, human batch execution, and 11 tests
  passing in the supplied log. The final server-port error is separate from the
  successful experiments. No tests or model fits were rerun for this prose edit.
- Updated root/work READMEs, stable handoff, plan completion note, current snapshot,
  and AI audit. Added audit entries 33 (supported personal batch evidence) and
  34 (new consolidation with human wording review pending). Older historical
  evidence and existing member sign-offs were retained.
- Checks: generated numeric tables from archived JSON; checked confusion counts,
  source hashes, result equality, report links, audit structure, and Git whitespace.
  Detailed results: `verification/final-findings-documentation-check-2026-11-22.json`.
- Commit: not committed. Exact next step: review this consolidated wording,
  finish additional teammate verification, refresh/rehearse the final presentation,
  and use a user-controlled commit/push and submission.

### November 27 2026 Devin’s earlier-baseline reproducibility check

- Devin updated `AI_AUDIT.md` entry 13 and his team-status row;
  added `verification/devin-entry13-verification-2026-11-27.json`. Retained the
  historical 10-test statement and separately recorded today’s 11-test run.
- Supplied terminal output: Python 3.10.22, scikit-learn 1.2.2, Scapy 2.6.1,
  TShark 4.6.9; experiment with `--model knn --unlabeled-capture
  original/Dataset/10action1.pcap`, output `outputs/devin-entry13-check`.
  `cmp` against `verification/paired-study-with-reference.json` returned 0.
  `python -m unittest discover -s our_work/tests -v` reported 11 tests, OK.
  Scapy MAC-lookup warnings did not fail that supplied run. The record preserves
  full command arguments and identifies chat output as the human-run evidence.
- Results: 349/509 benign false alarms, zero labeled prediction changes for
  each edit, and 31/557 changes under RST on the unlabeled authors’ trace.
  The agent independently compared existing report bytes and counts; it did
  not rerun training or tests. No original-paper reproduction is claimed.
- Entries 19–21 retain their feasibility limits. No human provenance/pairing
  audit, final two-model rerun sign-off for Devin, or review of this new wording
  is inferred. Next: Devin reviews the audit wording; provenance/source and
  packet-pairing inspection is needed for a broader entry 13 sign-off.
- Commit: not committed (observed HEAD `2997eba`). No code, setup, or supported
  behavior changed; README and stable AI handoff edits were unnecessary.


### November 30 2026 dataset source explanation

- Rojan requested an explicit explanation of where the data came from inside
  the data folder. Expanded `data/iot23/README.md` with the CTU v2 download
  mirror, dataset creators and collection institution, exact excerpt counts,
  label provenance, and separate train/test roles. The final model fits use
  750 rows from the 1,001-packet training pool; the held-out set contains
  500 malicious and 509 benign packets.
- Distinguished the paper's MUD, Mon(IoT)r, PingPong, and 12-device testbed data
  from our replacement IoT-23 experiment. Explained the limited roles of the
  authors' unlabeled `10action1.pcap` and `Govee.pcap` recordings.
- Reused the paper Section V-A, public CTU mirror, and Zenodo source checks from
  the preceding source review. Checked stated counts against each JSON label
  manifest and verified all four excerpt hashes. Existing script and command
  guide edits were preserved. No model, capture, label, or research result changed.
- Added audit entry 38 for this AI-assisted documentation update, with human
  wording review pending. Commit: not committed. Exact next step: review this
  source explanation for the presentation and use the existing test commands.

### November 30 2026 reproduction using supplied author testbed profiles

- Rojan authorized reproduction with an original author dataset and clarified
  that the professor did not preselect seven recordings. Stopped asking for
  such a list. Selected the three profile PCAPs explicitly wired into the
  authors' `DeviceProfileTrain.py`, using its exact device-IP predicates.
- Added the small `scripts/reproduce_author_testbed.py` runner. TShark reads
  only supplied data and prepares `pptp.csv` with the authors' six fields.
  Manual IDs 1/2/3 represent the three source devices, following the authors'
  manual device labeling mechanism. No anomaly labels inferred or fabricated.
- Ran the unmodified `original/trainandtest.py`. Extracted 2,779 rows; its
  dropna retained 2,717. Its 75/25 split fitted 2,037 and tested 680, with seed
  8 and hash seed 0. kNN k=5 correctly predicted 670, missed ten (98.53%).
  Confusion matrix: [[42,0,0],[0,496,3],[1,6,132]]. The original console calls
  this a Decision Tree, but the actual saved estimator is KNeighborsClassifier.
- Checked k=1/3/5/7/9 on the same split: 98.38/98.53/98.53/98.82/98.97%.
  The default k=5 remains the baseline; no best-parameter test claim made.
  There is no source-frame overlap, but 165 flows span the random split and
  508/680 test vectors are present in training. Majority-class accuracy: 73.38%.
- Generated a copy of `validation.py` changing only the expected model filename
  from its mismatched RF artifact to the kNN artifact actually saved by the
  released trainer. All 2,717 predictions match the saved model. Preserved all
  files in `original/`; checked all 46 against their upstream-copy hashes.
- A repeat run matched the scientific report and all 680 test prediction rows
  exactly. Independently recounted the confusion matrix. Ran the existing
  unittest suite: 11 tests, OK. No packages installed, external experiment data
  downloaded, live device controlled, or IoT-23 experiment changed.
- Read paper Sections IV-B/C and V-A/B and inspected Figure 7. Its testbed kNN
  bar is approximately 92% anomaly identification. Our device-ID task and
  subset/split differ, so our 98.53% does not verify or contradict that score.
  Original anomaly/event labels and matching evaluation assignments remain
  unresolved. This is a released-script reproduction on supplied data, not a
  completed reproduction of the paper's anomaly metric.
- Saved `verification/author-testbed-results-2026-11-30.json`,
  `author-testbed-trainer-2026-11-30.log`, `author-testbed-run-2026-11-30.log`,
  and `author-testbed-verification-2026-11-30.json`. Full generated outputs stay
  in the already ignored `outputs/pcap_extraction/author-testbed/` directory.
  Added `ORIGINAL_TESTBED_REPRODUCTION.md`, README pointer, pipeline audit
  follow-up, AI handoff priority, and AI audit row 39. Human review pending.
- Actual command: `.venv-presentation/bin/python -m
  our_work.scripts.reproduce_author_testbed --tshark /opt/homebrew/bin/tshark`.
  Commit: not committed (HEAD `2051567`); no staging, commit, or push. Next:
  review the scoped output and resolve the paper's anomaly labels/evaluation
  definition before presenting an anomaly accuracy reproduction claim.

### November 30 2026 attempted completion of original anomaly-score verification

- Rojan requested completion of the remaining original-paper reproduction gap.
  Checked the public GitHub release with the connected GitHub read tools:
  `main` and `dataset`, all 19 reachable commit trees, 47 unique historical file
  paths, and releases. No prepared CSV/standalone label table or saved classifier
  appeared in those paths; release list is empty. Saved the exact commit/path
  inventory in `verification/author-label-release-check-2026-11-30.json`.
- Verified the learned classes of the current supplied-data kNN are [1,2,3].
  The original code's class-name dictionary mentions anomaly ID 0, but that
  dictionary does not train a class or implement an unknown-pattern rejection
  rule. This fit cannot predict class 0 without a different training table/rule.
- Added only an optional `--probe-anomaly` diagnostic to the existing runner.
  It freezes the recorded training flag encoding and reports predictions only
  on supplied `anomaly.pcap`; unseen encodings would be excluded explicitly.
  Actual source: 46,637 frames, 23,092 complete TCP rows, zero unseen flag rows.
  Predictions: ID1 4,105; ID2 14,624; ID3 4,363; ID0 zero. There is no verified
  anomaly truth, so no accuracy, recall, or false-alarm score was computed.
  There are 38 frames involving selected device IPs, which does not establish
  their normality or anomaly status. No filename-derived ground truth imposed.
- Actual command: `.venv-presentation/bin/python -m
  our_work.scripts.reproduce_author_testbed --probe-anomaly --output-dir
  our_work/outputs/pcap_extraction/author-testbed-probe`. The baseline remains
  670/680, confusion [[42,0,0],[0,496,3],[1,6,132]], and all 2,717 original
  validation predictions still match the saved model. Probe counts and their
  total were checked against the generated JSON. No model modification or
  external experiment dataset was introduced.
- Saved `verification/author-anomaly-probe-2026-11-30.json` and its run log.
  Updated the scoped reproduction report, current snapshot and audit entry 40.
  The numerical published anomaly result remains unverified: original class-0
  labels/event annotations and the matching evaluation definition are needed.
  This finding does not prove that the authors' published model is inaccurate.
- Commit: not committed (HEAD `2051567`); no staging, commit, or push.
  Human review pending. Exact next step: obtain the experiment's labeled table
  or equivalent verified annotation mapping before claiming the paper's anomaly
  accuracy reproduced. Keep the documented device-only result separate.

### November 30 2026 labeled replication on the original MUD benchmark

- Rojan authorized whichever original paper dataset supports a defensible result.
  Corrected the earlier misunderstanding: MUD is an original benchmark in
  Table III, while IoT-23 was the replacement source. Selected a small two-device
  TCP SYN sample with independent publisher attack metadata, rather than
  inventing anomaly labels for the authors' own unlabeled testbed captures.
- Downloaded official MUD June 1 mixed PCAP (2,874,852,804 bytes), 64 MiB HTTP
  206 ranges from benign May 28 and May 29, annotations.zip and attackinfo.xlsx.
  Spreadsheets workflow read the original workbook cells for devices and
  attacker. Used annotation epoch timestamps, not its misdecoded date cells.
  Raw files remain under the already ignored outputs/pcap_extraction/mud/raw/.
- Added scripts/prepare_mud.py and scripts/reproduce_mud.py. Normal labels use
  publisher benign files with device MAC/IP checks; attack labels require an
  annotated local SYN window plus attacker IP and target MAC/IP/port/flags.
  No whole-window labeling, filename-only malicious labels, or prediction-based
  labels. Explicit first-frame caps were fixed before fitting. The included
  compact data retain original capture/frame provenance and packet bytes.
- Training pool: 400 normal May 28 packets and 400 requests from 1/10 pps
  episodes; test: 400 normal May 29 packets and 400 requests from disjoint
  100 pps episodes. The unchanged original/trainandtest.py fits 600 of the
  training pool's 800 rows (seed 8); its 200-row internal holdout is separate
  from the 800-row external test. Learned classes are 0 (attack) and 1 (normal).
- Actual external result: TP 400, FN 0, FP 0, TN 400; accuracy, attack precision,
  recall and F1 100%, false-positive rate 0%. The same fit split with
  k=1/3/5/7/9 also scores 100%. Both internal and external scores are recorded
  distinctly. The six released flag category codes are kept through the existing
  consistent numeric adapter; other flag masks use its distinct stable codes.
  This preprocessing choice is declared, not claimed as the unpublished table.
- All 1,600 sample rows/label joins were checked against independently decoded
  selected original packet bytes and official metadata. An initial unbatched
  editcap call exceeded its selection limit; the row-count assertion caught
  the truncated output. Corrected to <=400 selections per copy, concatenated
  in source order, and rechecked every packet field/label. No affected packet
  sample was accepted as verified before the correction.
- The test attack class has only two signatures; both occur in fitting. Overall
  567/800 test vectors occur in fitting. This is a restricted, balanced packet
  sample, not all MUD devices, attacks/events, or the full published split.
  Figure 7's MUD kNN bar is approximately 91%; our 100% is not an exact
  reproduction of that broader score or a demonstrated improvement.
- Repeated the included-data runner: results JSON and all 800 test predictions
  match exactly. Independently recounted the confusion matrix; checked prepared
  hashes and all 46 original-file hashes. Existing unit suite: 11 tests, OK.
  Source/code/data and metrics are ready for the scoped reproducibility check.
  No source classifier, dependency file, earlier IoT-23 output or live device
  was changed. No grade, full-framework completion or human verification claimed.
- Data/metadata/packet sample package: about 556 KB in data/mud/. Protocol and
  comparison: MUD_REPRODUCTION.md. Evidence: verification/mud-replication-
  results-2026-11-30.json, mud-replication-run-2026-11-30.log,
  mud-replication-trainer-2026-11-30.log, and
  mud-replication-verification-2026-11-30.json. Updated README, final-report
  follow-up, AI handoff, current snapshot and AI audit entry 41.
- Actual rerun command: `.venv-presentation/bin/python -m
  our_work.scripts.reproduce_mud`. It uses the included compact files, with
  no raw download or TShark required for model fitting/evaluation.
- Commit: not committed (HEAD 2051567); no staging, commit or push. Exact next
  step: Rojan/teammate personally run and inspect the result and annotation rules,
  record their actual verification in audit entry 41, and present the scope and
  paper comparison without claiming an exact full-benchmark reproduction.


### November 30 2026 codebase cleanup

- Removed the unused Govee reference detector, demo runner and their three
  tests. Preserved their dated result records. Moved the initial environment,
  neural and hardware import checks, the device-only reproduction runner and
  earlier slides into `archive/`; fixed the archived runner's repository path.
- Kept MUD replication, five traffic edits, kNN/forest support, preparation,
  packet-edit verification and the optional IoT-23 results page active.
  Moved shared metrics into `scripts/evaluation.py` so MUD does not import the
  IoT-23 experiment runner for those counts. No metric logic changed.
- Shortened the main README, file guide and assistant handoff; consolidated
  the command guide and corrected archive/report links. Removed tracked Finder
  metadata and ignored future .DS_Store files. Input data and original authors'
  files were preserved. Existing audit content was left unchanged.
- Ran MUD and both full six-condition IoT-23 suites: all three JSON reports
  match the saved reports byte for byte. All eight retained unit tests passed.
  Checked original-file hashes, documentation links and Git whitespace.
- Not committed; no staging or push. HEAD `2051567`; origin/main has one newer
  team-audit commit. Next: review the cleanup and MUD evidence, record actual
  human verification, then sync the remote audit before the user commits.


### November 30 2026 repository layout and reproduction guide

- Moved current reports to `reports/`, notes/handoff to `docs/`, the notebook
  to `notebooks/`, and earlier investigation reports to `archive/reports/`.
  Moved the main test guide to root `TEST_COMMANDS.md`; separated the IoT-23
  commands into `docs/TRAFFIC_TEST_COMMANDS.md`.
- Grouped the 62 existing evidence files by experiment/purpose. Their bytes are
  preserved. Updated documentation links, including audit link destinations
  only; no audit wording, entries, attribution or verification status changed.
- The main guide now gives the current-Mac activation and MUD command, points
  to the actual train/test tables, shows the expected 400/0/0/400 result, and
  provides a comparison against the grouped saved report. Fixed notebook root
  discovery so it works from its new folder without altering saved outputs.
- Original author files, active script names, data locations and experiment
  definitions are unchanged. Not committed; no staging or push. Verification
  checks below cover links, original hashes, the notebook and documented rerun.
- Verification completed: the exact documented MUD activation/run/comparison
  command passed and matched its relocated saved report. All eight tests pass.
  The moved notebook runs from `notebooks/` and exports the expected 809 rows
  to a temporary test output; its existing saved cell outputs were preserved.
  All 62 evidence file hashes and all 46 original source hashes match. Both
  cached IoT-23 reports match relocated evidence; local documentation links
  and Python syntax were checked. Audit content changes are link destinations
  only, with unchanged wording and entry count.


### November 30 2026 entry-script readability

- Separated the MUD entry script into named data checks, trainer input,
  original training, evaluation, saving and output steps. Kept the same data,
  model settings, label rules and report fields. Console output now names the
  counts directly; detailed checks remain in the saved report.
- Shortened the main README, command guide and script guide. Kept dataset
  sources, scope limits, references and verification links available.
- The run's result JSON and all packet predictions match the saved version
  byte for byte. All 46 original hashes match and all eight tests pass.
  Documentation links, Python syntax and Git whitespace checks passed.
- Not committed; no staging or push. Next: review the entry guide and perform
  the existing human verification step before submission.
