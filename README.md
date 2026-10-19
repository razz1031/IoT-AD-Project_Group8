# IoT-AD-Project_Group8

CS 4371 Computer System Security, Fall 2026.

Our proposed research compares the released IoT-AD implementation on original
and deliberately disturbed network captures. The current milestone is a tested
dependency setup and verification tools. The research baseline, disturbance
generator, and scientific comparison are still to be implemented.

## Research goal and agreed scope

**How do controlled traffic delays and disturbances affect the released IoT-AD
implementation's anomaly detection performance?**

Run original and Scapy-modified copies of the same held-out recordings through
one fixed trained IoT-AD detector and feature pipeline. Validate packet edits
using small controlled samples, automated checks, and Wireshark. Compare paired
predictions and metrics supported by trustworthy labels. Hardware is not required.
See the [Scapy experiment plan](our_work/SCAPY_RESEARCH_OPTIONS.md).

Adding a timing detector or improving the algorithm is a deferred optional
follow-up, not the proposal's main task. Results may show an effect, no effect,
or deterioration. Other papers are background references rather than additional
systems to benchmark. The course's separate scholarly lineage requirement still
needs verified earlier/later citation relationships.

## Start here

| Reader or task | Read this |
| --- | --- |
| Coding assistant starting or resuming work | [AGENTS.md](AGENTS.md), then [AI_README.md](AI_README.md) |
| Current research status and exact next step | [Research progress](our_work/RESEARCH_PROGRESS.md) |
| Install or rerun checks | Setup sections below; use only [requirements.txt](requirements.txt) |
| Dependency failures or older environment versions | [Dependency report](our_work/DEPENDENCY_COMPATIBILITY.md) |
| Course record of AI contributions and human checks | [AI_AUDIT.md](AI_AUDIT.md) |

Open this team repository as the workspace for a new coding chat, or explicitly
ask the assistant to read `AI_README.md`. Keep research state in the progress log
and append evidence after substantive work. The AI guide explains that update
routine; these Markdown files do not update themselves while the project is idle.

## What has actually been checked

On 2026-10-17, the core environment passed 32 checks covering imports, syntax,
real PCAP extraction, a Scapy read/write check, and offline script execution with
synthetic fixtures. Five missing-input/path blockers were reproduced; three
complete workflows were not run. These are dependency checks, not a reproduction
of the paper's detection accuracy or latency.

- TShark 4.6.9 extracted all 809 packets in the supplied `original/Dataset/10action1.pcap`.
- The original `trainandtest.py`, `validation.py`, `traindeviceinteraction.py`,
  `Rollback.py`, and `CPUusage.py` ran with controlled fixture inputs where needed.
- TensorFlow/Keras 2.12 completed a tiny synthetic fit in a separate environment,
  but the original neural script still has an import error and missing inputs.
- The three identifiable device packages imported; physical devices were not tested.
- The authors' repository and application scripts were not modified.

See [dependency compatibility report](our_work/DEPENDENCY_COMPATIBILITY.md) for exact versions,
limitations, errors, evidence, and the next step.

## Source and tested platform

- [Paper accepted preprint](https://arxiv.org/abs/2306.06764).
- [Authors' repository](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector).
- Tested source commit: `482ed7f600287c487cd7685e5843bc7696c8d566`.
- Tested interpreter: Python 3.10.6, arm64, with Tcl/Tk 8.6.
- Tested OS: macOS 15.4.1 on Apple M1. Other platforms/interpreters are unverified.

These are experimentally checked versions, not the authors' documented original
environment: their repository does not specify one. Newer Python 3.10 patch
releases have not been checked in this run.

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
    scripts/                   Our compatibility check scripts
    verification/              Saved results, logs, and source hashes
```

The original source and complete dataset were copied locally into `original/`,
preserving the authors' paths. `DeviceStateData.py` contains hardcoded device
keys and remains untracked/excluded from Git, so a fresh clone omits it. The
manifest describes the 46-file local import. Keep this directory as the baseline. Put our traffic modification scripts and experiments in `our_work/`
when we build them. No new detection algorithm or traffic modifier exists yet.
The separate `IoT-anomaly-detector` checkout remains unchanged.

Read the [authors' README](original/README.md) for their documentation and
[our work guide](our_work/README.md) for our setup additions. Original file hashes
and the upstream commit are recorded in
[the copy manifest](our_work/verification/upstream-copy-manifest.json).

For the existing local project:

```bash
cd /Users/rojanregmi/Desktop/Security/4371/IoT-AD-Project_Group8
```

The setup was committed as `8c90a4f`; its push was verified earlier. A fresh copy
uses the team repository:

```bash
git clone https://github.com/razz1031/IoT-AD-Project_Group8.git
cd IoT-AD-Project_Group8
```

No Git history was copied from the authors' checkout. The team repository keeps
its existing history. The October 18 scope/documentation updates are local and
not committed or pushed; see the current research progress log.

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
cross-platform lock. Scapy is used for capture inspection and is the planned tool
for modifying copies of recordings; it is not imported by the upstream scripts.

The previous core, neural, and hardware dependency files have been removed as
installation files. Their complete contents are preserved in the
[dependency report](our_work/DEPENDENCY_COMPATIBILITY.md) for future reference.
TensorFlow/Keras and live-device packages are not needed for this experiment
and are not installed by `requirements.txt`.

Tk is part of the interpreter installation, not a package to add with pip.
The local Homebrew Python 3.12.14 failed `import tkinter` because `_tkinter`
was absent. This does not establish that all Python 3.12 setups are incompatible.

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

## Next research step

The current action is recorded in [Research progress](our_work/RESEARCH_PROGRESS.md):
inspect preprocessing and establish what labels are supported by one real capture
before training a baseline or building the disturbance script. Update that log as
research advances. Current gaps are described in [AI_README.md](AI_README.md).

The repository does not include the prepared CSVs or pretrained models expected
by the scripts. These are generated inputs; their absence alone does not prove
that the paper's core algorithm is missing. Synthetic fixture scores are not
research findings. Use [AI_AUDIT.md](AI_AUDIT.md) for relied-on AI outputs and human
verification. Final demo data, verified scholarly lineage references, and research
reproduction instructions remain to be completed.
