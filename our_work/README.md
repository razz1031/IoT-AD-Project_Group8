# Our research work

This folder contains Group 8's additions to the IoT-AD research project. The
unaltered authors' implementation and data are in `../original/`.

| Location | What it contains |
| --- | --- |
| [RESEARCH_PROGRESS.md](RESEARCH_PROGRESS.md) | Current milestone, evidence, decisions, session history, and exact next step |
| [SCAPY_RESEARCH_OPTIONS.md](SCAPY_RESEARCH_OPTIONS.md) | Agreed original-versus-disturbed traffic experiment using one fixed detector; timing-detector extension deferred |
| [../requirements.txt](../requirements.txt) | The only installation file for the current offline experiment |
| [DEPENDENCY_COMPATIBILITY.md](DEPENDENCY_COMPATIBILITY.md) | Tested versions, optional dependency history, and all six archived requirement snapshots |
| `scripts/verify_environment.py` | Core compatibility and fixture checks |
| `scripts/verify_neural.py` | Legacy neural import and small synthetic training probe |
| `scripts/verify_hardware_imports.py` | Imports and API names only; no device communication |
| `verification/` | Saved evidence from checks, plus original-file provenance |

The verification scripts are our tools. They are not the authors' application
code and do not implement our proposed traffic-disturbance experiment yet.

Our main task is to modify copies of recordings with Scapy and compare original
and disturbed inputs through the same trained IoT-AD detector. An algorithm
improvement is optional later. No physical hardware or extra research-system
benchmarks are required for this agreed experiment.

Put future traffic modification and research experiment code here. Keep
`../original/` unchanged so we can compare our work with the baseline. Run setup
commands from the repository root, following [the main README](../README.md).
The existing team audit is [AI_AUDIT.md](../AI_AUDIT.md).

Resume from the exact next step in [RESEARCH_PROGRESS.md](RESEARCH_PROGRESS.md).
Coding assistants should read [AI_README.md](../AI_README.md) and the root
[AGENTS.md](../AGENTS.md), then update the progress snapshot and history after
substantive work. The AI audit records course verification; the progress log
records the research work itself.
