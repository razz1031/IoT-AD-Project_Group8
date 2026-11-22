# Group 8 AI verification log

**Course:** CS 4371 Computer System Security, Fall 2026
**Paper:** *IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices*
**Tools recorded:** Instructor-provided AI review (model not recorded), Google
NotebookLM with Gemini (proposal ideas), GPT-5.6 Sol, and Codex (GPT-6).

We used AI assistance for code, troubleshooting, repeatable test commands,
and draft explanations. Rojan directed the experiment, ran the original local
demonstrations, and reviewed the reported results and final writing. Additional
reruns and comparisons used AI-assisted terminal automation, with commands and
logs saved as evidence. The entries below record each member's actual checks.
[Research findings](our_work/FINAL_REPORT.md) · [Test command page](our_work/TEST_COMMANDS.md)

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
| 1 | 2026-10-18 | Reproducibility Checker | Pointed out that the released packet classifier does not use timing, and suggested a timing experiment. | OK (source observation) | Partially | Automated checks covered the packet scripts and Section IV-B of the paper. The paper's event-level design does use duration; the narrower scripts do not read it as a model input. The proposed timing detector wasn't built. See the [Scapy plan](our_work/SCAPY_RESEARCH_OPTIONS.md). | Sign-off pending |
| 2 | 2026-10-18 | Reproducibility Checker | Made a new timing detector the main goal. | OC | No | Rojan Regmi checked the AI suggestion against the Task 3 proposal on October 18. The proposal asked for changes to the traffic with the detector held fixed. We corrected the plan and kept the timing detector as a possible follow-up. | Rojan Regmi (identified the mismatch) |
| 3 | 2026-10-31 | Reproducibility Checker | Wrote a Scapy tool for five traffic edits, plus tests and output manifests. | OK (tool check) | Yes | Rojan Regmi ran the six tests with Scapy 2.6.1 and generated five variants from the 207-frame Govee capture. All six tests passed. The subsequent field, count, and hash checks are recorded separately. [Smoke-test log](our_work/RESEARCH_PROGRESS.md#november-1-2026-paper-review-and-modifier-smoke-test). | Rojan Regmi (verified the modifier run) |
| 4 | 2026-11-01 | Reproducibility Checker | Compared the paper's event signatures with the three inputs chosen by the released packet scripts. | OK (source summary) | Partially | The automated check compared Section IV of the accepted preprint with the local training and validation code. The two paths have different scope. Exact equivalence with the final IEEE text was not checked. | Sign-off pending |
| 5 | 2026-11-01 | Reproducibility Checker | Added a tool to compare each Govee variant to its source and found MUD annotations. | OK (edit checks) | Partially | The [edit checker](our_work/verification/pcap-disturbance-verification.json) confirmed five expected edits and six tests passed. MUD annotations were inspected, but the matching raw MUD capture was not used. | Sign-off pending |
| 6 | 2026-11-01 | Reproducibility Checker | Built a prototype that compares packets with one exact Govee reference. | OK (prototype check) | Partially | The clean capture matched the reference and each known edit raised the expected alert. Eight tests passed. This check did not measure attack detection or false alarms on independent traffic. [Saved results](our_work/verification/baseline-signature-detector-results.json). | Sign-off pending |
| 7 | 2026-11-01 | Reproducibility Checker | Added a one-command runner for the Govee demo. | OK (demo check) | Partially | `python -m our_work.scripts.run_demo --overwrite` regenerated the variants and flagged all five changes. Nine tests passed at this stage. This is still the separate Govee reference demo. | Sign-off pending |
| 8 | 2026-11-01 | Reproducibility Checker | Found that the release is missing the prepared CSV and saved model, and that its training and validation paths use different models. | OK (source inspection) | Partially | The automated check compared the public repository, the local files, and the scripts listed in the [pipeline audit](our_work/ORIGINAL_PIPELINE_AUDIT.md). No label documentation supported using `anomaly.pcap` as ground truth. | Sign-off pending |
| 9 | 2026-11-01 | Reproducibility Checker | Recommended removing the unused local MUD annotation downloads. | OK (project scope) | Partially | The user directed the removal after Automated checks covered that the Govee demo did not read those files. The matching MUD capture was absent. | User directed removal; verification sign-off pending |
| 10 | 2026-11-01 | Archaeologist | Found PingPong as earlier work and Quasim (2026) as a citation lead. | OK (citation check) | Partially | I reviewed the original PingPong (NDSS 2020) paper and compared it with IoT-AD (2024). PingPong identifies smart-home events using packet lengths and directions, and IoT-AD cites PingPong and uses its dataset for evaluation. I also checked Mohammad Tabrez Quasim's 2026 paper, "Dynamic anomaly detection in IoT environments: a multi-model machine learning approach," on the official Springer website. IoT-AD appears as reference #13. Quasim proposes TriFusion-AnomNet, a separate ensemble anomaly-detection approach. The available article preview does not establish direct reuse of IoT-AD's dataset, code, or detection framework. | Raj Shrestha |
| 11 | 2026-11-07 | Reproducibility Checker | Adapted the supplied notebook to export the same six columns as the released preprocessor. | OK (one-capture check) | Yes | Rojan Regmi confirmed his review of the notebook output on November 7. The AI-assisted run used the notebook with TShark 4.6.9 and matched all 809 rows to the saved extraction. In all 557 complete rows, the field called `DestinationPort` held the source port. The notebook did not assign labels. | Rojan Regmi (verified notebook output) |
| 12 | 2026-11-07 | Reproducibility Checker | Wrote padding code that added a byte without updating the frame length stored in the PCAP. | CW | No | The automated check read the saved copies with TShark and found zero changed length inputs on the first run. After the fix, all 1,009 labeled test frames reported one extra byte. A test now checks the length after saving and reopening the file. | Teammate rerun pending |
| 13 | 2026-11-07 | Student Researcher | Built the paired study with a five-nearest-neighbor model trained once on IoT-23. | OK (limited experiment) | Partially | Automated checks covered the label sources, the flow matches, separate train/test capture hashes, and paired frames. The [saved run](our_work/verification/paired-study-with-reference.json) showed 349 false alarms out of 509 benign test packets, zero IoT-23 prediction changes, and 31/557 changes under RST on the unlabeled authors' trace. The repo rerun matched the saved JSON; all 10 automated tests passed. | Sign-off pending |
| 14 | 2026-11-07 | Archaeologist | Found a 2025 preprint by Worae and Mastorakis that uses IoT-AD's recordings for a new privacy experiment. | OK (direct data reuse) | Yes | I reviewed Worae and Mastorakis (2025), Section V confirms that the researchers used IoT-AD traffic data for their privacy experiments. They compared original and obfuscated traffic samples. This verifies direct dataset reuse, but not reuse of IoT-AD's original anomaly detection model. | Raj Shreshtha |
| 15 | 2026-11-07 | Student Researcher | Drafted the report, results table, and slides for Tasks 4–6. | OK (draft) | Partially | The automated check compared the materials with the rubric, proposal, and saved results, and rendered the slides. Rojan confirmed final report reading on November 22. The earlier slides still need the final six-condition results and team review before presenting. | Rojan Regmi (report reading complete); final slide review pending |
| 16 | 2026-11-07 (from proposal) | Reviewer | Instructor AI review: IoT-AD combines detection, tracking spread, and recovering affected devices. | OK | Yes | The proposal cites Sections IV-D/E on interaction trees and rollback. An AI-assisted review rechecked the accepted preprint. | Aiden Salinas |
| 17 | 2026-11-07 (from proposal) | Reviewer | Instructor AI review: device interactions can continue while checks run, so an anomaly can spread before rollback. | OK | Yes | The proposal cites Section IV-E, which says that validation is asynchronous. An AI-assisted review rechecked the passage. | Aiden Salinas |
| 18 | 2026-11-07 (from proposal) | Reviewer | Instructor AI review: IoT-AD traded some accuracy for lower resource use versus the tested neural models. | OK | Yes | The proposal added the figures from Section V-B3. An AI-assisted review rechecked the section. Those are the authors' results, not ours. | Aiden Salinas |
| 19 | 2026-11-07 (from proposal) | Student Researcher | NotebookLM proposed testing evasion with delay, fragmentation, and padding. | OK (limited feasibility) | Partially | The proposal selected this direction. We implemented delay and padding as controlled file edits. We did not test fragmentation or demonstrate successful evasion. | Devin Suskic |
| 20 | 2026-11-07 (from proposal) | Student Researcher | NotebookLM proposed a simulated testbed for multiple protocols. | OK (recorded suggestion) | Partially | The proposal ruled it out for the two-month schedule. We did not build it or test whether it was technically possible. | Devin Suskic |
| 21 | 2026-11-07 (from proposal) | Student Researcher | NotebookLM proposed federating the existing models by sharing weight updates. | OC | Partially | The proposal called it feasible, but we did not implement it. The released nearest-neighbor model keeps examples rather than learned weights, so sharing weights would require a different model or design. | Devin Suskic |
| 22 | 2026-11-07 | Student Researcher | Rewrote the research notes and audit to explain the work, results, and remaining checks in plain language. | OK (documentation) | Yes | Automated checks covered the stated counts and comparisons against the saved experiment JSON and checked the Markdown links. That initial edit added no measurements or human sign-offs. On November 22, Rojan explicitly confirmed reading and reviewing the updated research notes and audit. | Rojan Regmi (confirmed documentation review, 2026-11-22) |
| 23 | 2026-11-07 | Student Researcher | Explained each of the five traffic tests and what the benign or malicious classifier predicted. | OK (documentation) | Yes | The automated check compared the [labeled results](our_work/verification/paired-study-results.json) and [combined results](our_work/verification/paired-study-with-reference.json) and checked all five counts and the paired drop score. Rojan confirmed reading the findings and reviewed the displayed model outputs on November 22. The findings are in the [final report](our_work/FINAL_REPORT.md#what-each-edit-showed). | Rojan Regmi (confirmed findings review, 2026-11-22) |
| 24 | 2026-11-07 | Reproducibility Checker | Ran the released kNN trainer with a temporary labeled CSV and rebuilt a Random Forest from the released profile method. | OK (new fits) | Partially | Automated checks covered the common 750 training rows, saved all five paired comparisons, and checked the original validation script against the new forest on clean and RST traffic. It matched all 1,009 predictions per condition. The [follow-up](our_work/FINAL_REPORT.md#follow-up-with-the-authors-scripts) explains the remaining missing artifacts. | Sign-off pending |
| 25 | 2026-11-07 | Reproducibility Checker | Tested one-byte padding and TCP reset together on the same packets with each fixed model. | OK (one tested combination) | Partially | TShark checked both fields after saving. The automated check compared predictions packet by packet against both single edits. On the labeled set, kNN matched padding alone and Random Forest matched reset alone. Rojan Regmi confirmed the combined-edit capture check in Wireshark on November 7. See the [combined results](our_work/FINAL_REPORT.md#what-happened-when-we-combined-two-edits). | Rojan Regmi (Wireshark). Prediction sign-off pending. |
| 26 | 2026-11-07 | Reproducibility Checker | Checked whether the combined edit and the matching single edit changed the same packets. | OK (saved-capture cross-check) | Partially | The automated check read the saved PCAPs directly with TShark and rescored all 1,009 labeled and 557 unlabeled TCP frames for each model without the paired runner. There were zero prediction disagreements between the combined edit and the matching single edit. Torii frames 12 and 50 show which fields and predictions changed. Rojan Regmi confirmed the Wireshark portion on November 7. [Packet audit evidence](our_work/verification/combined-edit-packet-audit.json). | Rojan Regmi (Wireshark). Prediction sign-off pending. |
| 27 | 2026-11-22 | Reproducibility Checker | Built the local results page and compared the individual model reports with saved evidence. | OK (reported outputs) | Yes | Rojan ran the 10-test suite and both model demonstrations, shared their terminal output, and confirmed his review of the displayed findings on November 22. The automated check compared the new labeled reports with saved evidence and checked model switching, paired counts, and reload in Chrome. Verification covers these runs and reported outputs. | Rojan Regmi (local runs and confirmed output review, 2026-11-22) |
| 28 | 2026-11-22 | Reproducibility Checker | Added commands for individual tests and a sixth test combining all five edits, with AI assistance. | OK (reviewed results for one order) | Yes | I directed this extension and reviewed the reported results. AI-assisted terminal runs evaluated both six-condition suites, checked packet IDs, and ran all 11 automated tests. The combined test scored 909 surviving source packets once and changed 288 kNN predictions and 20 forest predictions. I verified the reported findings and read their explanation. I later personally ran the combined forest test and the five separate forest tests; the [saved verification](our_work/verification/rojan-random-forest-verification-2026-11-22.json) records the results. [Results](our_work/FINAL_REPORT.md#what-happened-when-we-combined-all-five-edits). | Rojan Regmi (AI-assisted work and confirmed results review, 2026-11-22) |
| 29 | 2026-11-22 | Student Researcher | Used AI assistance to organize the final results, explain the proposal adaptation, and update the report and project notes. | OK (final reading and review) | Yes | I read the updated report and documentation and checked that the explanation matched the findings we discussed and the outputs I reviewed. Automated comparisons checked the numerical tables against the saved JSON and checked the document links. I confirmed completion of my final reading and review. | Rojan Regmi (read and reviewed, 2026-11-22) |
| 30 | 2026-11-22 | Reproducibility Checker | Ran the five individual tests and all-five combined test, with AI assistance for code and comparison. | OK (personal forest rerun and reviewed kNN outputs) | Yes | I first directed the AI-assisted 12-command rerun and reviewed its outputs. I then personally ran `run_test delay 100`, `length`, `drop`, `duplicate`, `tcp-flags`, and `combined-all` with `MODEL=author-random-forest`, and provided my terminal output. All six generated JSON reports match the archived forest conditions, baselines, settings, and inputs. RST changed 24 predictions; all five together changed 20 on the surviving set. The [personal run record](our_work/verification/rojan-random-forest-verification-2026-11-22.json) and [terminal log](our_work/verification/rojan-random-forest-rerun-2026-11-22.log) preserve my checks. The earlier separate kNN reruns remain AI-assisted. A later terminal log shows my own batch execution of both six-condition suites and 11 passing tests; [entry 33 evidence](our_work/verification/rojan-both-models-verification-2026-11-22.json) records the additional scope. Another teammate's independent verification is pending. | Rojan Regmi (personally ran and checked all six forest conditions, 2026-11-22; reviewed kNN outputs) |
| 31 | 2026-11-22 | Student Researcher | Reworded the audit in the student's voice and added one command reference page for modification, detection, parameter changes, and presentation checks. | OK (documentation and command check) | Partially | The revision credits Rojan's direction and confirmed review while retaining AI-assisted execution and the original run evidence. The command page reuses the saved scripts and separates modification-only output from model detection. Its shell blocks and a delay example were checked. Rojan subsequently used the setup function and all six forest commands successfully. The later both-model presentation batch and 11-test run now have personal terminal evidence (entry 33). The separate kNN helper loop and modification-only example retain their stated automated checks; no personal execution of those specific command forms is claimed. | Rojan Regmi (six forest commands used); other sections partly checked |
| 32 | 2026-11-22 | Student Researcher | Used AI assistance to show detected packets, missed packets, false alarms, normal accepted packets, and accuracy for each test type on the local page. | OK (display checks) | Partially | Automated browser checks compared both six-condition tables with the saved reports and exercised model switching, combined-test selection, and reload. The selected test retains before/after counts; technical change counts are collapsed. No classifier, experiment result, or dataset label changed. | Rojan's review of this display revision pending |
| 33 | 2026-11-22 | Reproducibility Checker | Recorded Rojan's later personal six-condition batch for both models and the successful unit-test run. | OK (supported execution record) | Yes | Rojan supplied terminal text showing both model report completions, before/after counts, comparisons, and 11 tests passing. AI-assisted checks confirmed both current presentation JSON reports match archived evidence byte for byte. The log's final occupied-port error came after successful experiments and tests. [Both-model evidence](our_work/verification/rojan-both-models-verification-2026-11-22.json) and [unaltered terminal text](our_work/verification/rojan-both-models-rerun-2026-11-22.log) retain provenance. This establishes batch execution, not separate kNN helper invocations or a new teammate review. | Rojan Regmi (personal execution shown in supplied terminal output) |
| 34 | 2026-11-22 | Student Researcher | Consolidated all measured findings, original/edited confusion counts, converter and validation checks, interpretation, and completion limits into the final research report and project notes. | OK (evidence-based consolidation) | Partially | AI-assisted documentation checks generated tables from saved results and checked counts, reference integrity, evidence links, and audit structure. Preserved the five individual tests, both combinations, first-fit history, and study limitations. No new model training, attack experiment, unit run, performance improvement, or human sign-off was invented. | Rojan's review of this latest wording and another teammate's verification pending |

## What we learned from the two biggest AI mistakes

**#2 — Read the proposal before changing the plan.** The user spotted that the
suggested timing detector would answer a different question. We kept the
classifier fixed and changed one part of the traffic at a time.

**#12 — Check the saved file, not just the code.** The padding code looked right
and ran successfully, but the model still read the old frame length. TShark
showed the discrepancy. A save-and-reopen test now catches it. A teammate can
recheck frame 1 of the original and padded `21-1.pcap`: 102 bytes should become
103 bytes.

## Final research review

There are **34 entries**, including the two historical failures discussed in
Task 6. Rojan confirmed review of the reported model results and local page on
November 22. Entries 27 and 28 record that verification, with execution and
review attributed separately. His earlier proposal, modifier, notebook, and
Wireshark checks remain in entries 2, 3, 11, 25, and 26. Raj's literature review
remains in entries 10 and 14.

The status of earlier source-only or broader claims remains scoped to their
recorded evidence. In particular, an output review does not establish a full
independent code audit, an exact reproduction of the original fitted detector,
or personal execution not shown by the logs. Later terminal evidence supports
Rojan's six forest helper commands, both-model six-condition batch, and 11 passing
unit tests. It does not establish separate invocations of the kNN helper loop. The original code failures in
entries 2 and 12 remain recorded as failures with their corrections.

The final research report and six-condition outputs are complete for the
adapted study. Entry 29 records the latest documentation edit separately from
Rojan's prior confirmation of the findings. He subsequently confirmed reading
the updated documents, completing the wording review in entry 29. Entry 30
records the later independent condition reruns. Entry 33 adds supported personal
batch execution. Entry 34 records the newly consolidated report; earlier reading
approval does not automatically approve this new wording. The linked older slides
need the final results for presentation.
Confirm proposal and Quanta submission, the final Git commit/push, presentation,
and peer feedback separately. No Quanta article or Quanta AI-use record was
available in this checkout. [Completion checklist](our_work/FINAL_REPORT.md#completion-and-verification)

## Team verification status

Rojan's explicit confirmation completes his final reading and review. It does
not add a new verification claim for another member. Existing named checks are
retained below. A teammate can complete an outstanding check by recording their
name, date, command or source, and observed result in the relevant audit row.

| Member | Verification already recorded | Additional verification still to record |
| --- | --- | --- |
| Rojan Regmi | Proposal scope, modifier run, notebook, Wireshark review, local model demonstrations, final reading, reviewed kNN outputs, and personal execution of all six individual/combined forest commands, both-model six-condition batch, and 11 passing tests. Entries 2, 3, 11, 22, 23, 27–30, and 33. | Review of the latest consolidated findings text and another teammate's independent rerun verification remain pending. Separate kNN helper invocations are not claimed. |
| Aiden Salinas | Reviewer checks against the paper, entries 16–18. | No additional sign-off on the final six-condition study is recorded. |
| Raj Shrestha | Literature checks in entries 10 and 14, including direct reuse of IoT-AD recordings by the later privacy paper. | The broader Quasim reuse claim remains limited by the available preview. No additional experimental rerun sign-off is recorded. |
| Devin Suskic | AI idea appendix and scope decisions, entries 19–21. | Verification remains partial for those claims; technical feasibility and the federated-weight suggestion retain their stated limits. No final experimental rerun sign-off is recorded. |
| Additional teammate, not yet named | No independent final six-condition rerun review recorded. | Review entry 30, reproduce the six conditions with each model, compare JSON with archived results, and record actual checks. |

Other source-inspection and prototype rows retain their historical status.
The outstanding checks do not change the measured results. They remain visible
for the team to finish its shared verification and submission responsibilities.
