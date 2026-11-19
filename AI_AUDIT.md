# Group 8 AI verification log

**Course:** CS 4371 Computer System Security, Fall 2026
**Paper:** *IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices*
**Tools recorded:** Instructor-provided AI review (model not recorded), Google
NotebookLM with Gemini (proposal ideas), GPT-5.6 Sol, and Codex (GPT-6).

This log records the claims, ideas, and code we used or had to correct. For the
research story and the numbers, see [what we did and found](our_work/FINAL_REPORT.md).

**How to read the status:** “Partially” means some checks are recorded and
the full claim still needs human verification. A teammate may have checked one
part, as noted in that row. “No” means the original claim or code failed its check.
Use “Yes” only after a teammate verifies the scoped claim and records their
name, date, and evidence. Rows from the proposal were added from the existing
filled copy.

| Code | Meaning |
| --- | --- |
| FC | A citation is fabricated or doesn't support the claim |
| NA | A named API, flag, or function doesn't exist |
| MR | A real source's result was reported incorrectly |
| CW | The code runs but does the wrong thing |
| OC | The claim goes beyond the evidence |
| OK | The limited claim passed the check described in that row |

## Log

| # | Date | Role | What AI suggested or produced | Category | Verified? | What was checked and what happened | Team member |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2026-10-18 | Reproducibility Checker | Pointed out that the released packet classifier does not use timing, and suggested a timing experiment. | OK (source observation) | Partially | Codex checked the packet scripts and Section IV-B of the paper. The paper's event-level design does use duration; the narrower scripts do not read it as a model input. The proposed timing detector wasn't built. See the [Scapy plan](our_work/SCAPY_RESEARCH_OPTIONS.md). | Sign-off pending |
| 2 | 2026-10-18 | Reproducibility Checker | Made a new timing detector the main goal. | OC | No | Rojan Regmi checked the AI suggestion against the Task 3 proposal on October 18. The proposal asked for changes to the traffic with the detector held fixed. We corrected the plan and kept the timing detector as a possible follow-up. | Rojan Regmi (identified the mismatch) |
| 3 | 2026-10-31 | Reproducibility Checker | Wrote a Scapy tool for five traffic edits, plus tests and output manifests. | OK (tool check) | Yes | Rojan Regmi ran the six tests with Scapy 2.6.1 and generated five variants from the 207-frame Govee capture. All six tests passed. The subsequent field, count, and hash checks are recorded separately. [Smoke-test log](our_work/RESEARCH_PROGRESS.md#november-1-2026-paper-review-and-modifier-smoke-test). | Rojan Regmi (verified the modifier run) |
| 4 | 2026-11-01 | Reproducibility Checker | Compared the paper's event signatures with the three inputs chosen by the released packet scripts. | OK (source summary) | Partially | Codex compared Section IV of the accepted preprint with the local training and validation code. The two paths have different scope. Exact equivalence with the final IEEE text was not checked. | Sign-off pending |
| 5 | 2026-11-01 | Reproducibility Checker | Added a tool to compare each Govee variant to its source and found MUD annotations. | OK (edit checks) | Partially | The [edit checker](our_work/verification/pcap-disturbance-verification.json) confirmed five expected edits and six tests passed. MUD annotations were inspected, but the matching raw MUD capture was not used. | Sign-off pending |
| 6 | 2026-11-01 | Reproducibility Checker | Built a prototype that compares packets with one exact Govee reference. | OK (prototype check) | Partially | The clean capture matched the reference and each known edit raised the expected alert. Eight tests passed. This check did not measure attack detection or false alarms on independent traffic. [Saved results](our_work/verification/baseline-signature-detector-results.json). | Sign-off pending |
| 7 | 2026-11-01 | Reproducibility Checker | Added a one-command runner for the Govee demo. | OK (demo check) | Partially | `python -m our_work.scripts.run_demo --overwrite` regenerated the variants and flagged all five changes. Nine tests passed at this stage. This is still the separate Govee reference demo. | Sign-off pending |
| 8 | 2026-11-01 | Reproducibility Checker | Found that the release is missing the prepared CSV and saved model, and that its training and validation paths use different models. | OK (source inspection) | Partially | Codex compared the public repository, the local files, and the scripts listed in the [pipeline audit](our_work/ORIGINAL_PIPELINE_AUDIT.md). No label documentation supported using `anomaly.pcap` as ground truth. | Sign-off pending |
| 9 | 2026-11-01 | Reproducibility Checker | Recommended removing the unused local MUD annotation downloads. | OK (project scope) | Partially | The user directed the removal after Codex checked that the Govee demo did not read those files. The matching MUD capture was absent. | User directed removal; verification sign-off pending |
| 10 | 2026-11-01 | Archaeologist | Found PingPong as earlier work and Quasim (2026) as a citation lead. | OK (citation check) | Partially | I reviewed the original PingPong (NDSS 2020) paper and compared it with IoT-AD (2024). PingPong identifies smart-home events using packet lengths and directions, and IoT-AD cites PingPong and uses its dataset for evaluation. I also checked Mohammad Tabrez Quasim's 2026 paper, "Dynamic anomaly detection in IoT environments: a multi-model machine learning approach," on the official Springer website. IoT-AD appears as reference #13. Quasim proposes TriFusion-AnomNet, a separate ensemble anomaly-detection approach. The available article preview does not establish direct reuse of IoT-AD's dataset, code, or detection framework. | Raj Shrestha |
| 11 | 2026-11-07 | Reproducibility Checker | Adapted the supplied notebook to export the same six columns as the released preprocessor. | OK (one-capture check) | Yes | Rojan Regmi confirmed his review of the notebook output on November 7. Codex ran the notebook with TShark 4.6.9 and matched all 809 rows to the saved extraction. In all 557 complete rows, the field called `DestinationPort` held the source port. The notebook did not assign labels. | Rojan Regmi (verified notebook output) |
| 12 | 2026-11-07 | Reproducibility Checker | Wrote padding code that added a byte without updating the frame length stored in the PCAP. | CW | No | Codex read the saved copies with TShark and found zero changed length inputs on the first run. After the fix, all 1,009 labeled test frames reported one extra byte. A test now checks the length after saving and reopening the file. | Teammate rerun pending |
| 13 | 2026-11-07 | Student Researcher | Built the paired study with a five-nearest-neighbor model trained once on IoT-23. | OK (limited experiment) | Partially | Codex checked the label sources, the flow matches, separate train/test capture hashes, and paired frames. The [saved run](our_work/verification/paired-study-with-reference.json) showed 349 false alarms out of 509 benign test packets, zero IoT-23 prediction changes, and 31/557 changes under RST on the unlabeled authors' trace. The repo rerun matched the saved JSON; all 10 automated tests passed. | Sign-off pending |
| 14 | 2026-11-07 | Archaeologist | Found a 2025 preprint by Worae and Mastorakis that uses IoT-AD's recordings for a new privacy experiment. | OK (direct data reuse) | Yes | I reviewed Worae and Mastorakis (2025), Section V confirms that the researchers used IoT-AD traffic data for their privacy experiments. They compared original and obfuscated traffic samples. This verifies direct dataset reuse, but not reuse of IoT-AD's original anomaly detection model. | Raj Shreshtha |
| 15 | 2026-11-07 | Student Researcher | Drafted the report, results table, and slides for Tasks 4–6. | OK (draft) | Partially | Codex compared the materials with the rubric, proposal, and saved results, and rendered the slides. The team still needs to review them before presenting. | Sign-off pending |
| 16 | 2026-11-07 (from proposal) | Reviewer | Instructor AI review: IoT-AD combines detection, tracking spread, and recovering affected devices. | OK | Yes | The proposal cites Sections IV-D/E on interaction trees and rollback. Codex rechecked the accepted preprint. | Aiden Salinas |
| 17 | 2026-11-07 (from proposal) | Reviewer | Instructor AI review: device interactions can continue while checks run, so an anomaly can spread before rollback. | OK | Yes | The proposal cites Section IV-E, which says that validation is asynchronous. Codex rechecked the passage. | Aiden Salinas |
| 18 | 2026-11-07 (from proposal) | Reviewer | Instructor AI review: IoT-AD traded some accuracy for lower resource use versus the tested neural models. | OK | Yes | The proposal added the figures from Section V-B3. Codex rechecked the section. Those are the authors' results, not ours. | Aiden Salinas |
| 19 | 2026-11-07 (from proposal) | Student Researcher | NotebookLM proposed testing evasion with delay, fragmentation, and padding. | OK (limited feasibility) | Partially | The proposal selected this direction. We implemented delay and padding as controlled file edits. We did not test fragmentation or demonstrate successful evasion. | Devin Suskic |
| 20 | 2026-11-07 (from proposal) | Student Researcher | NotebookLM proposed a simulated testbed for multiple protocols. | OK (recorded suggestion) | Partially | The proposal ruled it out for the two-month schedule. We did not build it or test whether it was technically possible. | Devin Suskic |
| 21 | 2026-11-07 (from proposal) | Student Researcher | NotebookLM proposed federating the existing models by sharing weight updates. | OC | Partially | The proposal called it feasible, but we did not implement it. The released nearest-neighbor model keeps examples rather than learned weights, so sharing weights would require a different model or design. | Devin Suskic |
| 22 | 2026-11-07 | Student Researcher | Rewrote the research notes and audit to explain the work, results, and remaining checks in plain language. | OK (documentation) | Partially | Codex checked the stated counts and comparisons against the saved experiment JSON and checked the Markdown links. No new measurements or human sign-offs were added. | Sign-off pending |
| 23 | 2026-11-07 | Student Researcher | Explained each of the five traffic tests and what the benign or malicious classifier predicted. | OK (documentation) | Partially | Codex compared the [labeled results](our_work/verification/paired-study-results.json) and [combined results](our_work/verification/paired-study-with-reference.json) and checked all five counts and the paired drop score. The findings are in the [final report](our_work/FINAL_REPORT.md#what-each-edit-showed). | Sign-off pending |
| 24 | 2026-11-07 | Reproducibility Checker | Ran the released kNN trainer with a temporary labeled CSV and rebuilt a Random Forest from the released profile method. | OK (new fits) | Partially | Codex checked the common 750 training rows, saved all five paired comparisons, and checked the original validation script against the new forest on clean and RST traffic. It matched all 1,009 predictions per condition. The [follow-up](our_work/FINAL_REPORT.md#follow-up-with-the-authors-scripts) explains the remaining missing artifacts. | Sign-off pending |
| 25 | 2026-11-07 | Reproducibility Checker | Tested one-byte padding and TCP reset together on the same packets with each fixed model. | OK (one tested combination) | Partially | TShark checked both fields after saving. Codex compared predictions packet by packet against both single edits. On the labeled set, kNN matched padding alone and Random Forest matched reset alone. Rojan Regmi confirmed the combined-edit capture check in Wireshark on November 7. See the [combined results](our_work/FINAL_REPORT.md#what-happened-when-we-combined-two-edits). | Rojan Regmi (Wireshark). Prediction sign-off pending. |
| 26 | 2026-11-07 | Reproducibility Checker | Checked whether the combined edit and the matching single edit changed the same packets. | OK (saved-capture cross-check) | Partially | Codex read the saved PCAPs directly with TShark and rescored all 1,009 labeled and 557 unlabeled TCP frames for each model without the paired runner. There were zero prediction disagreements between the combined edit and the matching single edit. Torii frames 12 and 50 show which fields and predictions changed. Rojan Regmi confirmed the Wireshark portion on November 7. [Packet audit evidence](our_work/verification/combined-edit-packet-audit.json). | Rojan Regmi (Wireshark). Prediction sign-off pending. |

## What we learned from the two biggest AI mistakes

**#2 — Read the proposal before changing the plan.** The user spotted that the
suggested timing detector would answer a different question. We kept the
classifier fixed and changed one part of the traffic at a time.

**#12 — Check the saved file, not just the code.** The padding code looked right
and ran successfully, but the model still read the old frame length. TShark
showed the discrepancy. A save-and-reopen test now catches it. A teammate can
recheck frame 1 of the original and padded `21-1.pcap`: 102 bytes should become
103 bytes.

## Before presenting

There are **27 entries**, including two recorded failures of the original claim
or code. Rojan Regmi checked the proposal in #2, the modifier run in #3, the
notebook output in #11, and the combined captures in Wireshark for #25–26.

For each claim you rely on, add your name, the date, and what you personally
checked. To complete the remaining checks, rerun the demo and compare the JSON,
then read the cited section of the newer paper. To reproduce Rojan’s Wireshark
check for entry #26, compare clean `21-1.pcap` with `21-1.length-and-tcp-flags.pcap`
in Wireshark. Frame 12 should go from 60 bytes with ACK to 61 bytes with RST.
Frame 50 should go from 91 bytes with PSH + ACK to 92 bytes with RST. The saved
evidence compares each prediction because two tests can have matching totals
and still disagree on individual packets.
[Example frames and results](our_work/FINAL_REPORT.md#what-happened-when-we-combined-two-edits)

The final report lists the remaining checks. No Quanta article or Quanta
AI-use record was available here. Add the actual record if the team relied on
AI for that role. [Team checklist](our_work/FINAL_REPORT.md#team-completion-checklist)
