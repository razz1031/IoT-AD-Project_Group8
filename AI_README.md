# AI handoff for the IoT AD research project

Use this guide to understand the project before making changes. The live research
state belongs in [our_work/RESEARCH_PROGRESS.md](our_work/RESEARCH_PROGRESS.md);
this file records stable scope, decisions, and working rules. Last reviewed:
November 1, 2026. Recheck current files and Git rather than assuming this snapshot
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

Establish a working baseline on original recordings, use Scapy to modify copies,
validate edits on small controlled samples and in Wireshark, then run both input
conditions through the same trained detector and preprocessing. The experimental
comparison changes the traffic, not the detection algorithm. No effect or worse
results can be valid findings; beating the original paper is not required.

The earlier AI suggestion to make a new timing detector the main goal expanded
beyond this proposal. Treat it as a deferred optional extension, not an adopted
requirement. The [Scapy experiment plan](our_work/SCAPY_RESEARCH_OPTIONS.md)
records the corrected scope and retains the earlier idea as optional history.

Other papers provide background; the current experiment does not benchmark their
systems. Separately verify the course's requested citation lineage: earlier
foundational work and newer work acknowledging/building on IoT-AD. The newer
papers previously suggested have not been verified to meet that relationship.

- Use the existing implementation and recordings as the starting point.
- Physical devices and a new live network are not required for the proposed scope.
- A detector improvement is optional after the proposed traffic study, not its main goal.
- Do not replace this scope with a complete smart-home controller, federated learning,
  or neural-network rewrite unless the user changes the project direction.
- The proposal/rubric were supplied in chat, not checked into this repository.
  This is the working summary; consult the actual assignment if scope is disputed.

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
  `RandomForest_profilespingpong.pkl`. Decide and document a consistent model path.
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
