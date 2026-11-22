# AI handoff for the IoT AD research project

Use this guide to understand the project before making changes. The live research
state belongs in [our_work/RESEARCH_PROGRESS.md](our_work/RESEARCH_PROGRESS.md);
this file records stable scope, decisions, and working rules. Last reviewed:
November 22, 2026. Recheck current files and Git rather than assuming this snapshot
is still current.

## Read first

1. [AGENTS.md](AGENTS.md): repository instructions and update duties.
2. [Research progress](our_work/RESEARCH_PROGRESS.md): current milestone, evidence,
   blockers, history, and the exact next action.
3. [Main README](README.md): environment setup and supported checks.
4. [Dependency report](our_work/DEPENDENCY_COMPATIBILITY.md) when environment issues
   matter; [AI_AUDIT.md](AI_AUDIT.md) when recording relied-on AI contributions.
5. Inspect only the source files and evidence needed for the next task.

At session start, confirm repository identity and local state:

```bash
pwd
git status --short --branch
git log -3 --oneline
```

The team repository is `razz1031/IoT-AD-Project_Group8`. This is a computer
security research project, separate from the user's GO/GO AVI application work.
If opened outside this repository, first locate the intended checkout instead
of editing a similarly named project.

## What we are investigating

Paper: **IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices**.

The user's pasted proposal defines the main research question:
**How do controlled traffic delays and disturbances affect the released IoT-AD
implementation's anomaly detection performance?**

The final study keeps each fitted model fixed and edits copies of held-out
recordings. It evaluates five individual edits and one all-five combination
with kNN trained by the authors' script and a rebuilt Random Forest. The order
for the combined condition is delay, padding, RST, dropping, then duplication.
Original packet IDs keep comparisons aligned after dropping and duplication.
The earlier first kNN fit and two-edit follow-up remain as historical evidence.

The experiment and report are complete for the adapted scope. Missing original
training artifacts required new fits on labeled IoT-23 captures. The original
author recording supplies a separate prediction-sensitivity check. The full
published system remains unreproduced. Rojan confirmed review of the reported
findings on November 22. His own individual runs and previous notebook/Wireshark
checks are recorded separately from AI-assisted six-condition execution. Resume
from the final presentation/submission checklist rather than reopening the
completed experiment without a new research question.
The AI suggestion to make a new timing detector the main goal was rejected
after the user checked the proposal. Any such detector is a separate follow-up.
No physical devices or live attacks were tested.

[The README](README.md#research-references) records the scholarly lineage:
IoT-AD cites and uses PingPong, and a later preprint reuses IoT-AD traces to test
privacy techniques. That later paper does not extend the fitted detector.
Raj's source checks are recorded in audit entries 10 and 14. Record any
additional teammate checks with their actual scope.

## Where things belong

| Location | Role |
| --- | --- |
| [original/](original/) | Authors' source and recordings, preserved as baseline |
| [our_work/](our_work/) | Our new code, adaptations, checks, reports, and future experiments |
| [requirements.txt](requirements.txt) | The single active Python installation file |
| [Main README](README.md) | Human setup and project overview |
| [Research progress](our_work/RESEARCH_PROGRESS.md) | Mutable state, milestones, decisions, and session history |
| [Dependency report](our_work/DEPENDENCY_COMPATIBILITY.md) | Tested versions and six archived dependency lists |
| [verification/](our_work/verification/) | Historical check results and original-file hashes |
| [AI_AUDIT.md](AI_AUDIT.md) | Course AI verification log, distinct from research progress |

## Facts that must not get lost

- Upstream origin commit: `482ed7f600287c487cd7685e5843bc7696c8d566`.
  [The manifest](our_work/verification/upstream-copy-manifest.json) records all 46
  original file paths and hashes. The team's Git HEAD is a different history.
  The local `DeviceStateData.py` remains untracked/excluded because it contains
  device keys; a Git clone does not contain that file.
- Core compatibility was checked on Python 3.10.6, macOS 15.4.1, Apple M1, Tk 8.6,
  and TShark 4.6.9. Other platforms and interpreter versions remain unverified.
- The recorded 32 successful checks include imports, syntax, real capture
  extraction, and synthetic fixtures. They are not 32 research experiments.
- The Scapy modifier's six tests have passed, and five variants were
  generated from a small 207-packet Govee capture. This is a smoke test only;
  check the progress log for the separate prototype result and current state.
- A paired-file verifier now confirms the intended five changes and saves a
  report. Do not call it IoT-AD anomaly detection; it compares known modified
  files with their source.
- Two tests cover a separate single-reference signature detector prototype,
  and one integration test covers the one-command demo. The prototype flags the
  five known changes in this Govee trace. It is not the authors' trained detector,
  has not been calibrated on multiple normal traces, and has no accuracy or
  false-alarm result. Do not claim full IoT-AD reproduction.
- The previously downloaded MUD annotation and attack-description metadata were
  removed because the current Govee demo does not use them and the matching raw
  PCAP is absent. Reacquire them only if the team chooses to run a MUD-based
  experiment; the official daily captures can be very large.
- `pptp.csv`, `devicestate0.csv`, and the expected saved model are generated inputs
  that are not supplied. Their absence does not prove a missing core algorithm.
- The active original `trainandtest.py` trains kNN, while `validation.py` expects
  `RandomForest_profilespingpong.pkl`. The team's adaptation fits and scores one
  model in the same runner; it does not repair or replace the authors' scripts.
- The paper describes event-level signatures using packet fields plus event
  duration and direction, and evaluates four model families. The inspected local
  packet scripts select only `DestinationPort`, `Length`, and `FlagValue`.
  Timestamp-only edits leave those three selected inputs unchanged. Distinguish
  the paper's full design from the narrower released scripts; do not call a
  packet-only run a full reproduction.
- The current five PCAP edits are controlled perturbations, not labeled attacks.
  The Govee smoke-test capture has no verified anomaly labels in this project.
  The user chose not to use the downloaded MUD annotation files for this stage.
- `lightgovee` is unresolved in live device collection. It does not block the
  recorded-PCAP path. Do not add a fake implementation and call it a real device test.
- The optional Keras 2.12 probe can fit a tiny synthetic model. The upstream import
  `from keras.metrics.metrics import FalsePositives` fails; the public
  `from keras.metrics import FalsePositives` was tested successfully. No source fix
  was applied, and the full neural workflow has not been reproduced.

## How to advance the experiment

Begin with the exact next step in the progress log. Explain what input a block
receives, what it changes/returns, and where the result goes. Use plain language
and one manageable increment. Understanding is not demonstrated until the learner
can explain or predict the flow; do not invent a record of understanding.

For experiments, identify label provenance, the unit of prediction (packet,
event, or device), the train/test boundary, features, algorithm, and random seeds.
Hold out captures/sessions before applying training augmentation. Keep the model
fixed when comparing clean and modified versions of held-out traffic. Report
anomaly recall/false alarms only when verified anomaly labels support them;
otherwise clearly describe the narrower classification or invariance check.
Distinguish PCAP timestamp changes from measured processing time.

Do not claim that a method is novel, improves results, or reproduces the published
system without the corresponding literature or experiment evidence.

## Handoff after work

Follow the update checklist in [AGENTS.md](AGENTS.md). Update the progress snapshot,
append a dated history entry, link actual evidence, and state the exact next action.
Use "not run", "blocked", or "not committed" when that is the observed state.
Keep historical outputs unchanged and record corrections explicitly.

This guide relies on future assistants reading and maintaining these files during
work. It does not schedule runs or update itself while the project is idle.

## Research sources

- [Authors' accepted preprint](https://arxiv.org/html/2306.06764v1).
- [Pinned upstream source](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector/tree/482ed7f600287c487cd7685e5843bc7696c8d566).
- [Reported missing lightgovee helper](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector/issues/1).

The accepted preprint was inspected because the IEEE page blocked automated access.
Do not claim that the final published text was checked for exact equivalence.

## Final reading and team verification update

On November 22, Rojan explicitly confirmed reading all updated report and
documentation wording. His final reading/review is complete. AI-assisted terminal automation then ran
all five tests separately and the all-five combination for each model; all
12 commands matched saved evidence and all 11 unit tests passed. Existing
verification by other members is preserved. Another teammate's independent
review of the new execution record remains pending. [Team verification status](AI_AUDIT.md#team-verification-status)
records the current scope and named checks.

Use [the one-page command reference](our_work/TEST_COMMANDS.md) for student-run
modification and detection commands. The audit credits Rojan's confirmed review
and records additional automation accurately; retain the saved run metadata.

Rojan subsequently supplied terminal evidence of all six individual Random
Forest commands, followed by a batch running all six conditions for both models
and passing 11 unit tests. Both presentation reports match the archived evidence.
See audit entries 30 and 33 and the both-model verification JSON. The latter is
a batch, not a claim of separate kNN helper invocations.

The [findings summary](our_work/FINAL_REPORT.md#findings-summary) consolidates the
completed adapted experiment. Read it before answering general findings questions.
The local page's main table shows after-edit detection counts; the upper card
is the unedited IoT-23 test baseline, not the authors' original evaluation data.
Both current classifiers are new fits of authors' methods; neither is the older
Govee reference prototype. Prediction changes are not counts of attacks detected.
Rojan's earlier confirmed reading is preserved; review of the newly consolidated
wording and another teammate's independent verification remain pending.
