# IoT AD research progress

Last updated: November 22, 2026.

Maintain the current snapshot below and append substantive work to the history.
This is the canonical record of research progress, separate from the course
[AI audit](../AI_AUDIT.md). Guidance: [AI handoff](../AI_README.md).

## Where we are now

The implemented research study and final report are complete for the adapted
scope. Rojan Regmi confirmed review of the reported findings and local results
page, then explicitly confirmed reading all updated report/documentation
wording on November 22, 2026. His final reading/review is complete. Another
teammate's independent final rerun verification is still to be recorded. His earlier terminal output establishes that he ran
the 10-test suite and both five-condition model demonstrations, including the
padding-plus-RST follow-up. Codex executed the newer all-five runs and current
11-test suite; Rojan's latest confirmation records review of those outputs.

The final study compares five independent edits and one all-five condition
using newly fitted released-script kNN and rebuilt Random Forest models. The
same model is held fixed within every paired comparison. Training and test
captures remain separate. The combined order is delay, padding, RST, dropping,
then duplication. Each surviving source packet is scored once.

- **Five separate conditions:** kNN changes 320 decisions under padding. Forest
  changes 24 under RST. Other individual conditions leave paired decisions unchanged.
- **All five together:** 909 unique source packets remain in 999 stored frames.
  kNN catches 450/450 malicious packets, misses zero, and raises 450/459 false
  alarms. Forest catches 429/450, misses 21, and raises 212/459 false alarms.
  Prediction changes are 288 and 20, measured against the same surviving set.
- **Saved evidence:** `verification/all-five-author-knn.json` and
  `verification/all-five-author-random-forest.json`. Both local presentation
  reports match these files. Earlier first-fit, author-recording, and two-edit
  evidence remains available.
- **Verification:** all 11 automated tests passed, including source-packet ID
  tracking after dropping and duplication. Chrome showed six conditions, both
  models' combined counts, and working reload. Individual delay checks at
  100 ms and 1,000 ms on `21-1` left all 509 predictions unchanged.
- **Proposal adaptation:** the original fitted validation model, prepared CSV,
  and trusted labels for the author recording were unavailable. Accuracy uses
  labeled IoT-23 excerpts and new fits. Author-recording comparisons measure
  prediction changes. The original published results remain unreproduced.
- **Human checks:** Rojan's runs, output review, extraction notebook review,
  and earlier Wireshark checks are recorded in the AI audit. Raj's literature
  verification is recorded in entries 10 and 14. Remaining source-only AI
  claims retain their existing status.
- **Latest independent reruns:** Codex invoked each condition separately for
  each model, for 12 successful commands. All results matched the archived
  six-condition evidence, and all 11 unit tests passed. The commands and full
  reports are in `verification/independent-tests-author-knn.json` and
  `verification/independent-tests-author-random-forest.json`. Existing Aiden,
  Raj, and Devin verification is preserved in the audit; unconfirmed checks
  remain pending under their actual scope.
- **Git state:** these final additions are local and not committed. Base HEAD
  is `3c9b8ec`. No final push or course submission is established here.

The local presentation environment is `.venv-presentation` with Python 3.10.6,
Scapy 2.6.1, scikit-learn 1.2.2, and Homebrew TShark 4.6.10. The separate older
`.venv` uses Python 3.9.12. Use the documented presentation commands. Original
source files and the archived evidence have been preserved.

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
| [Paired study](verification/paired-study-results.json) | 65.4% clean accuracy; 349/509 benign false alarms; zero paired prediction changes | Adapted 5-NN, one malware family and two test captures |
| [Combined study](verification/paired-study-with-reference.json) | Same labeled results plus 31/557 RST prediction changes on an author trace | No ground truth on the author trace |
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
| Establish data/label provenance and feature extraction | 809 rows matched the archive; IoT-23 label sources documented | Original trace has no verified labels; the [dataset notes](data/iot23/README.md) explain the IoT-23 labels |
| Train and evaluate one real-data baseline | Ran a fresh 5-NN fit on two IoT-23 captures and held out two others | Exact author fit is unavailable; adaptation scope is documented |
| Implement and verify controlled PCAP disturbances | Modifier tests passed; separate prototype flags all five Govee changes | Controlled exact-reference demo only; not the authors' detector or an attack-accuracy result |
| Separate detector demo | One-command prototype flags five known changes; the current suite has 11 passing tests | Exact-reference demonstration only; no normal variability/false-alarm study or IoT-AD reproduction |
| Compare clean and disturbed held-out captures | Five individual edits and all-five combination completed for both models | Saved evidence, Rojan's individual runs and confirmed review; new combined runs executed by Codex |
| Evaluate an improvement, if adopted | Deferred; outside the main proposal experiment | Consider only after the fixed-detector traffic study and a team scope decision |
| Final research report and demonstration | Research code, data, six-condition results, report and webpage complete for adapted scope | Rojan's output review recorded; presentation refresh, commit/push and submission remain |

## Exact next step

Have another teammate review/reproduce the final condition reruns and record
their actual verification in the audit. Use the final six-condition results
to refresh and rehearse the presentation. Review the Git diff, then let the user choose the final commit and push. Confirm
proposal and Quanta submission, final repository submission, and peer feedback.
The experimental comparison is complete for the documented adapted scope.
[Final report and checklist](FINAL_REPORT.md#completion-and-verification) ·
[AI audit](../AI_AUDIT.md#log)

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

### November 7 2026 adapted PCAP extraction notebook

- Adapted the supplied TShark notebook as [pcap_extraction.ipynb](pcap_extraction.ipynb).
  It reads one PCAP and exports the six fields in the released preprocessor's
  order. It skips the supplied notebook's device-IP grouping and label assignment.
  The attached notebook and the authors' files were left untouched.
- Executed the adapted notebook in Jupyter with TShark 4.6.9 from a read-only
  Wireshark image. The 809 packet rows from `10action1.pcap` matched the
  [archived TShark output](verification/core/tshark-real-capture.log) row for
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
  changed a paired prediction. See [saved JSON](verification/paired-study-results.json).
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
  and none changed under the other edits. [Saved combined report](verification/paired-study-with-reference.json).
  The original trace has no verified ground truth, so no accuracy was scored.
- No author files changed. Exact upstream fit/recovery remain unavailable;
  human rubric actions and submission remain open.

### 2026-11-07 · Explained the final research in plain language (not committed)

- Put the question, method, results, and two important mistakes together in the
  [final report](FINAL_REPORT.md). Updated the project guides and marked the
  older experiment plan as historical so it no longer reads like unfinished work.
- Rewrote all [AI audit](../AI_AUDIT.md) entries without removing their history,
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
  [Saved results and source links](FINAL_REPORT.md#follow-up-with-the-authors-scripts).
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
  previous reports. [Combined evidence](FINAL_REPORT.md#what-happened-when-we-combined-two-edits).
- This run tested one specific pair at the original settings. The changes
  are local and uncommitted. Teammate verification is pending.

### 2026-11-07 · Consolidated the findings and checked the saved captures

- Updated the final report with all three clean results, the five individual
  edits, the combined condition, and two concrete examples.
- Rescored 1,009 labeled and 557 unlabeled TCP frames per model directly from
  the saved captures. Checked both lengths, flags, and packet identity fields.
  The relevant single edit matched the combined decisions on every frame.
  [Packet audit evidence](verification/combined-edit-packet-audit.json).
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
