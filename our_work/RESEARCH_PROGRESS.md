# IoT AD research progress

Last updated: November 1, 2026.

Maintain the current snapshot below and append substantive work to the history.
This is the canonical record of research progress, separate from the course
[AI audit](../AI_AUDIT.md). Guidance: [AI handoff](../AI_README.md).

## Current snapshot

| Item | Current observed state |
| --- | --- |
| Project | Group 8, CS 4371 Computer System Security, Fall 2026 |
| Research scope | Proposal: compare original and Scapy-modified held-out traffic through the same fixed trained IoT-AD detector; detector improvement is optional later |
| Current milestone | One-command reference-signature demo regenerates five variants and flags all five; all nine tests pass. Source inspection confirms the authors' prepared CSV/model artifacts are absent from the public repo and training/validation model paths disagree. |
| Upstream origin | `482ed7f600287c487cd7685e5843bc7696c8d566` |
| Team Git HEAD observed | `535f71a` on local `main`; saved fetched remote commit `52323d6` by Aiden adds an earlier modifier draft; live GitHub state not checked this session |
| Work commit | Current local `main` is two commits ahead of `origin/main`; current documentation/code changes are uncommitted. See live `git status` before staging. |
| Active dependencies | Root [requirements.txt](../requirements.txt), 22 tested core pins |
| Hardware | Not required for the agreed recorded-traffic experiment; no physical-device validation is claimed |
| Project environment | `.venv` has Scapy 2.6.1; all nine tests passed in the prior demo check. Current environment lacks scikit-learn and NumPy; pinned dependency install stalled and was interrupted. |
| TShark availability | Version 4.6.9 was tested from a temporary image, then unmounted; no `tshark` command found at handoff |
| Published metrics | Not reproduced |
| Human verification | No teammate verification or execution-flow teach-back recorded yet |

The five output PCAPs and JSON manifests were generated under
`our_work/outputs/pcap_disturbances/` from the 207-packet Govee profile capture.
All five manifests' source hashes matched the input; output hashes and counts
were checked. Intended timestamp, appended-byte, and TCP-flag changes were
checked with Scapy. This is a modifier smoke test only; it is not a detector run
or a labeled accuracy evaluation. The MUD metadata files were removed at the
user's request because the current Govee demo does not use them; the matching raw
MUD PCAP is also absent, so no MUD-based detector evaluation is claimed.

The separate `baseline_signature_detector.py` compares each trace with one exact
reference and reports changes in time gaps, packet lengths/order, TCP flags, and
direction. It matched the Govee reference and flagged each deliberate variant.
This is a controlled prototype result, not the authors' model and not a test of
normal-traffic false alarms or attack-detection accuracy.

The local baseline copy includes `original/DeviceStateData.py`, but that file is
untracked and was excluded from the push because it contains hardcoded device
keys. A GitHub clone therefore omits it. The 46-file hash manifest describes the
local imported source, not a claim that all 46 files are committed.

## Evidence and what it establishes

| Evidence | Recorded result | Limit |
| --- | --- | --- |
| [Core results](verification/core/core-results.json) | 32 PASS, 5 CONFIRMED_BLOCKER, 3 NOT_RUN | Includes import/syntax/fixture checks, not paper reproduction |
| [Real capture extraction](verification/core/tshark-real-capture.log) | 809 extracted records | Establishes parsing, not normal/anomaly labels |
| [Neural results](verification/neural-results.json) | Legacy imports and tiny fit partly work; one import fails | Complete neural experiments not run |
| [Device import results](verification/hardware-results.json) | Three package imports/API names pass; lightgovee unresolved | No physical devices tested |
| [Copy manifest](verification/upstream-copy-manifest.json) | 46 original files with SHA-256 hashes and current paths | Baseline provenance, not evidence of full system operation |
| [Dependency report](DEPENDENCY_COMPATIBILITY.md) | Tested versions, known blockers, six archived dependency lists | Only observed platform/version compatibility |
| [Prototype results](verification/baseline-signature-detector-results.json) | Clean Govee matched; all five controlled variants flagged by the separate prototype | One exact reference; not IoT-AD model performance or attack accuracy |
| [Original pipeline audit](ORIGINAL_PIPELINE_AUDIT.md) | No prepared CSV/model in local or public upstream tree; train/validation expect different models | Does not prove the paper's algorithm is missing; exact released pipeline is not runnable from available artifacts |

The consolidated requirements matched the tested environment in a pip dry run;
`pip check` reported no broken requirements. File reorganization checks verified
all 46 original hashes, source syntax, documentation paths, and Git whitespace.
No new model training or scientific evaluation was performed during documentation
and dependency-file cleanup.

## Milestones

| Milestone | Status | Evidence needed to complete it |
| --- | --- | --- |
| Preserve source, organize project, document dependencies | Setup committed as `8c90a4f` | Manifest and checks; `original/DeviceStateData.py` remains local/untracked because it contains device keys |
| Establish data/label provenance and feature extraction | Not started as a research pipeline | Traceable labels and a small real-data preview |
| Train and evaluate one real-data baseline | Not started | Defined task, held-out captures, reproducible model and justified metrics |
| Implement and verify controlled PCAP disturbances | Modifier tests passed; separate prototype flags all five Govee changes | Controlled exact-reference demo only; not the authors' detector or an attack-accuracy result |
| Separate detector demo | One-command prototype flags five known changes; 9 total unit tests pass | Exact-reference demonstration only; no normal variability/false-alarm study or IoT-AD reproduction |
| Compare clean and disturbed held-out captures | Not started | Same model/examples; saved measurements and interpretation |
| Evaluate an improvement, if adopted | Deferred; outside the main proposal experiment | Consider only after the fixed-detector traffic study and a team scope decision |
| Final demo and submission package | Pending | Reproduction commands, required demo data, verified references, completed AI audit |

## Exact next step

Follow the [Scapy experiment plan](SCAPY_RESEARCH_OPTIONS.md). The main comparison
is original versus disturbed recordings through the same trained IoT-AD detector.
The earlier recommendation to make a new timing detector the main task is
superseded by the user's pasted proposal. Do not add timing features or change the
model between conditions to force a difference; report invariance when verified.

The source-and-label walkthrough is recorded in
[ORIGINAL_PIPELINE_AUDIT.md](ORIGINAL_PIPELINE_AUDIT.md). Static inspection
confirmed that the public author repo and local checkout lack `pptp.csv` and a
saved model, training and validation use different model names/algorithms, and
the preprocessor contains a Windows-only path. The file `anomaly.pcap` has no
separate label documentation, so its filename alone is not treated as verified
ground truth. Do not run the unadapted Windows-path preprocessor against
`original/`; any new preview belongs in `our_work/`.

From that inspection, define the narrowest honest baseline task supported by
available labels, and make training and prediction use one documented model,
feature order, and preprocessing path. The separate prototype currently checks
the five deliberate changes against one exact reference; test it against separate
clean captures to measure false alerts. Then determine whether the original
IoT-AD pipeline can be adapted to consume the same captures. MUD is not part of
the current project files; reacquire its metadata and select a manageable
labeled PCAP segment only if the team chooses that dataset. Only then pass
original and modified versions through the same fixed baseline. If no trustworthy
anomaly labels are available, report feature/prediction sensitivity rather than
anomaly accuracy.

## Open questions

- What trustworthy event/device/anomaly labels are available for the supplied
  captures? What do the training script's class numbers actually represent?
- Are additional author-provided prepared inputs available, or must the team
  reconstruct/document them or select another labeled dataset used in the paper?
- What is the smallest meaningful baseline prediction task supported by the labels?
- Which of the five implemented disturbances are meaningful for the selected
  baseline and available labels? Timestamp-only edits do not affect the current
  three packet features unless the event pipeline uses timing.
- Which baseline algorithm/model artifact should training and validation share?
- The user has discussed these issues, but understanding of label creation,
  training versus inference, and evaluation has not been demonstrated by teach-back.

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
  `our_work/verification/pcap-disturbance-verification.json`.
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
  `our_work/verification/baseline-signature-detector-results.json`.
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
  `our_work/verification/demo-results.json`.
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
- Added [Scapy research options](SCAPY_RESEARCH_OPTIONS.md), with source evidence,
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
- Evidence: [original pipeline audit](ORIGINAL_PIPELINE_AUDIT.md),
  `our_work/verification/demo-results.json`, and the upstream repository linked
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
  report is `our_work/verification/demo-results.json`. This does not test the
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
