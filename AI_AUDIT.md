# AI_AUDIT - Team AI Verification Log

**CS 4371, Computer System Security, Fall 2026**

**Team name / number:** 8

**Paper:** *IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices*

**AI assistant(s) used (name and version, e.g., "ChatGPT (GPT-5), Claude (Sonnet 5)"):** GPT-5.6 Sol; Codex (GPT-6)


## How to Use This Log

AI use in this project is required, not banned. Every AI output your team relies on (a claim you repeat, a citation you include, code you commit, an idea you adopt) must appear here as one row, whether or not it turned out to be correct. You do not need to log throwaway drafts or outputs you discarded without using.

One log per team, kept in the root of your GitHub repository and updated as you work, not reconstructed at the end. Commit history should show it growing over the semester. The completeness and honesty of this log is graded under Project Code; catching an AI error earns credit, hiding one costs it.


## Categories

| Code | Category |
|---|---|
| **FC** | Fabricated citation (paper, author, or venue that does not exist or does not say what was claimed) |
| **NA** | Nonexistent API or function (library, method, flag, or parameter that does not exist) |
| **MR** | Misstated result (real source, but the number, finding, or claim is wrong) |
| **CW** | Code runs but is wrong (executes without error, output is incorrect) |
| **OC** | Overclaim (true in a narrow case, stated as general) |
| **OK** | Verified correct (the output survived verification) |


## Log

**Role is one of:** Reviewer, Archaeologist, Student Researcher, Reproducibility Checker, Quanta Correspondent. Add rows as needed.

| # | Date | Role | What the AI claimed or produced (short quote or summary) | Category | Verified? (yes / no / partially) | How you checked it (source, test, experiment) | Team member |
|---|---|---|---|---|---|---|---|
| 1 | 2026-10-18 | Reproducibility Checker | Released packet selectors omit timing; documented a proposed Scapy timing experiment and related research without claiming improvement or novelty. | OK (source observation only) | partially | Agent inspected trainandtest.py:67, validation.py:54, preprocessing, IoT-AD Section IV-B, official Scapy docs, and linked preprints in our_work/SCAPY_RESEARCH_OPTIONS.md. Proposed improvement untested; human verification pending. | Pending human review |
| 2 | 2026-10-18 | Reproducibility Checker | AI presented adding a timing detector as the main research goal, expanding beyond the team proposal. Corrected project notes: compare original and Scapy-disturbed traffic through the same fixed IoT-AD detector; detector changes are optional later. | OC | partially | User identified the scope mismatch by pasting the actual Task 3 proposal; agent aligned the documentation to that text. No experiment run; formal team verification of the updated files remains pending. | Pending human review |
| 3 | 2026-10-31 | Reproducibility Checker | Produced a Scapy script and synthetic tests for five separate PCAP traffic changes, plus run instructions and manifests. | OK | yes | User installed Scapy 2.6.1 in `.venv`; all 6 unit tests passed. The script generated five variants from the 207-packet Govee capture. Manifests, hashes, counts, and selected output field changes were checked. Wireshark review and detector inference were not run; no scientific result is claimed. | Pending human review |
| 4 | 2026-11-01 | Reproducibility Checker | Summarized the accepted paper's event-level signatures and contrasted them with the three features selected by the inspected released packet scripts. | OK (source summary) | partially | Checked the accepted preprint's Section IV and the local training/validation feature selections; documented the source and limits in `our_work/SCAPY_RESEARCH_OPTIONS.md`. IEEE final text equivalence, teammate review, and full-framework reproduction remain unverified. | Pending human review |
| 5 | 2026-11-01 | Reproducibility Checker | Added a paired-PCAP checker, ran it on all five Govee variants, reran six unit tests, and added public MUD annotation metadata with provenance. | OK (change verification only) | partially | All five expected changes were confirmed against the source and saved in `our_work/verification/pcap-disturbance-verification.json`; all 6 existing unit tests passed. This does not test IoT-AD or detect attacks. MUD annotations were inspected, but matching raw PCAP/model integration and teammate review remain pending. | Pending human review |
| 6 | 2026-11-01 | Reproducibility Checker | Added a separate one-reference signature detector prototype and used it to flag all five controlled changes in the Govee sample. | OK (prototype behavior only) | partially | Clean reference matched and each known variant triggered the corresponding feature alert; 8 unit tests passed. Results are in `our_work/verification/baseline-signature-detector-results.json`. This is not the authors' trained detector, has no multi-capture false-alarm evaluation, and does not establish attack detection accuracy. Human/team review pending. | Pending human review |
| 7 | 2026-11-01 | Reproducibility Checker | Added a one-command demo runner that regenerates five PCAP variants, runs the separate reference detector, and saves a reproducible JSON report. | OK (demo workflow only) | partially | `python -m our_work.scripts.run_demo --overwrite` matched the clean Govee reference and flagged all five deliberate changes. The integration test and all 9 project tests passed. This remains a single-reference prototype, not the authors' detector or an attack-accuracy evaluation. Human/team review pending. | Pending human review |
| 8 | 2026-11-01 | Reproducibility Checker | Reported that the public author repository lacks the prepared CSV/model artifacts required by the local train/validation scripts, and those scripts use mismatched model paths. | OK (source audit) | partially | Checked the authors' public GitHub `main` tree, local file inventory, and `preprocess.py`, `DeviceProfileTrain.py`, `trainandtest.py`, and `validation.py`. Details are in `our_work/ORIGINAL_PIPELINE_AUDIT.md`. The `anomaly.pcap` filename was not treated as verified packet labels. Human/team review pending. | Pending human review |
| 9 | 2026-11-01 | Reproducibility Checker | Advised that the MUD metadata files are not needed by the current Govee demo; at the user's direction removed the annotation archive, attack-information spreadsheet, and folder README. | OK (scope-specific cleanup) | partially | Confirmed the demo uses the bundled Govee PCAP and does not reference `our_work/data/mud/`; the matching raw MUD PCAP is absent. Updated current docs while retaining historical download notes. Human/team review pending. | Pending human review |
| 10 | 2026-11-01 | Archaeologist | Identified PingPong as an earlier paper cited and discussed by IoT-AD, and a 2026 paper whose reference list cites IoT-AD; explicitly left the newer-work “builds on” claim unverified. | OK (citation check only) | partially | Checked the IoT-AD preprint's related-work section and reference [10], the PingPong arXiv record, and the Springer publisher page/reference list for Quasim (2026), reference 13. The accessible Quasim preview does not establish that its method builds on IoT-AD's findings. Full-text/context and teammate review remain pending. | Pending human review |


## End-of-Semester Summary

*Fill in before the final demo.*

- **Total AI outputs logged:** ______
- **Verified correct:** ______
- **Failed verification:** ______

### The two most consequential AI failures
*Present these in Task 6, lessons learned.*

**Failure 1:**


**Failure 2:**


### Which verification habit saved your team the most time?
