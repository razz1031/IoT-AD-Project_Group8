# IoT AD research progress

Last updated: October 18, 2026.

Maintain the current snapshot below and append substantive work to the history.
This is the canonical record of research progress, separate from the course
[AI audit](../AI_AUDIT.md). Guidance: [AI handoff](../AI_README.md).

## Current snapshot

| Item | Current observed state |
| --- | --- |
| Project | Group 8, CS 4371 Computer System Security, Fall 2026 |
| Research scope | Proposal: compare original and Scapy-modified held-out traffic through the same fixed trained IoT-AD detector; detector improvement is optional later |
| Current milestone | Setup, source preservation, and compatibility checks complete; real-data baseline pending |
| Upstream origin | `482ed7f600287c487cd7685e5843bc7696c8d566` |
| Team Git HEAD observed | `8c90a4f` on `main`; local `origin/main` matches; verify again at the next session |
| Work commit | Setup/docs committed as `8c90a4f` (push verified in the preceding session); October 18 research notes are not committed |
| Active dependencies | Root [requirements.txt](../requirements.txt), 22 tested core pins |
| Hardware | Not required for the agreed recorded-traffic experiment; no physical-device validation is claimed |
| Project environment | No project `.venv` was present at handoff; earlier tests used temporary isolated environments |
| TShark availability | Version 4.6.9 was tested from a temporary image, then unmounted; no `tshark` command found at handoff |
| Published metrics | Not reproduced |
| Human verification | No teammate verification or execution-flow teach-back recorded yet |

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
| Implement one controlled PCAP disturbance | Not started | Before/after packet checks, explicit settings and seeds |
| Compare clean and disturbed held-out captures | Not started | Same model/examples; saved measurements and interpretation |
| Evaluate an improvement, if adopted | Deferred; outside the main proposal experiment | Consider only after the fixed-detector traffic study and a team scope decision |
| Final demo and submission package | Pending | Reproduction commands, required demo data, verified references, completed AI audit |

## Exact next step

Follow the [Scapy experiment plan](SCAPY_RESEARCH_OPTIONS.md). The main comparison
is original versus disturbed recordings through the same trained IoT-AD detector.
The earlier recommendation to make a new timing detector the main task is
superseded by the user's pasted proposal. Do not add timing features or change the
model between conditions to force a difference; report invariance when verified.

Explain and inspect `original/preprocess.py` and the labeling logic in
`original/DeviceProfileTrain.py` before adding a new implementation. Select one
small capture and define what its labels can legitimately represent. Do not
infer maliciousness from a filename such as `anomaly.pcap` alone.

The next manageable deliverable is a small real-capture field preview in
`our_work/`, accompanied by a record of the source capture, extracted fields,
and verified/unknown label information. This is not yet a trained baseline.
Use the tested core environment and ensure a TShark executable is available.
Do not run the unadapted preprocessing script against `original/` because it
uses a Windows-specific output path. Explain any adaptation before implementation.

After data preparation, align training and prediction on one model and document
the split and task. The original training script currently selects kNN while
validation expects a differently named random-forest model.

## Open questions

- What trustworthy event/device/anomaly labels are available for the supplied
  captures? What do the training script's class numbers actually represent?
- Are additional author-provided prepared inputs available, or must the team
  reconstruct/document them or select another labeled dataset used in the paper?
- What is the smallest meaningful baseline prediction task supported by the labels?
- Which disturbance and relative-timing definition should be tested once that
  baseline exists? Timestamp-only edits do not affect the current three features.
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
