# AI_AUDIT - Team AI Verification Log

**CS 4371, Computer System Security, Fall 2026**

**Team name / number:** 8

**Paper:** *IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices*

**AI assistant(s) used (name and version, e.g., "ChatGPT (GPT-5), Claude (Sonnet 5)"):**  GPT- 5.6 Sol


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
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |
| 7 | | | | | | | |
| 8 | | | | | | | |
| 9 | | | | | | | |
| 10 | | | | | | | |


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
