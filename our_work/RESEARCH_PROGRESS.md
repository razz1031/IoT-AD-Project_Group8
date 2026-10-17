# IoT AD research progress

Last updated: October 17, 2026.

Maintain the current snapshot below and append substantive work to the history.
This is the canonical record of research progress, separate from the course
[AI audit](../AI_AUDIT.md). Guidance: [AI handoff](../AI_README.md).

## Current snapshot

| Item | Current observed state |
| --- | --- |
| Project | Group 8, CS 4371 Computer System Security, Fall 2026 |
| Research scope | Compare original and controlled disturbed PCAP traffic using a consistent detector |
| Current milestone | Setup, source preservation, and compatibility checks complete; real-data baseline pending |
| Upstream origin | `482ed7f600287c487cd7685e5843bc7696c8d566` |
| Team Git HEAD observed | `799178d` on `main`; verify again at the next session |
| Work commit | Not committed; setup, copied source, and handoff changes are local |
| Active dependencies | Root [requirements.txt](../requirements.txt), 22 tested core pins |
| Hardware | Not required for the proposed offline experiment |
| Project environment | No project `.venv` was present at handoff; earlier tests used temporary isolated environments |
| TShark availability | Version 4.6.9 was tested from a temporary image, then unmounted; no `tshark` command found at handoff |
| Published metrics | Not reproduced |
| Human verification | No teammate verification or execution-flow teach-back recorded yet |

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
| Preserve source, organize project, document dependencies | Complete locally | Manifest, compatibility evidence, README; not committed |
| Establish data/label provenance and feature extraction | Not started as a research pipeline | Traceable labels and a small real-data preview |
| Train and evaluate one real-data baseline | Not started | Defined task, held-out captures, reproducible model and justified metrics |
| Implement one controlled PCAP disturbance | Not started | Before/after packet checks, explicit settings and seeds |
| Compare clean and disturbed held-out captures | Not started | Same model/examples; saved measurements and interpretation |
| Evaluate an improvement, if adopted | Not selected | A stated hypothesis and fair comparison; improvement not assumed |
| Final demo and submission package | Pending | Reproduction commands, required demo data, verified references, completed AI audit |

## Exact next step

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
