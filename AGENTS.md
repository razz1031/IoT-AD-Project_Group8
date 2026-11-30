# Instructions for coding assistants

This repository is Group 8's CS 4371 IoT-AD research project. Read
[AI_README.md](our_work/docs/AI_README.md) and the current snapshot in
[our_work/docs/RESEARCH_PROGRESS.md](our_work/docs/RESEARCH_PROGRESS.md) before substantive
research or implementation. Check the current code and Git state; live evidence
takes priority over dated notes. Use [README.md](README.md) for setup commands.

## Scope and boundaries

- The proposal's main experiment compares original and Scapy-modified PCAP copies
  through the same trained IoT-AD detector and preprocessing. Change the traffic,
  keeping the model fixed across the paired tests. Physical hardware is not required.
- Do not make adding timing features or improving the detector the main task.
  A timing detector is an optional follow-up only after baseline findings and a
  team decision. No effect or worse results are valid when honestly verified.
- Other research is background, not extra systems to benchmark. The course's
  separate scholarly lineage requirement needs real verified citation relationships.
- Preserve `original/` as the authors' baseline. Put our adaptations and experiments
  in `our_work/`, retaining recognizable source filenames when adapting a script.
- Keep one active dependency file: root `requirements.txt`. Record optional or
  superseded dependency sets in `our_work/docs/DEPENDENCY_COMPATIBILITY.md`.
- Explain one manageable coding step at a time. Answer short questions directly.
  Do not expand a setup or explanation request into a complete framework rebuild.
- Keep commits and pushes under the user's control; do not rewrite shared history.

## Research evidence

- Distinguish paper claims, observed source behavior, hypotheses, and our results.
- Missing generated CSVs/models do not alone prove that source algorithms are
  missing. Synthetic smoke checks do not reproduce the paper's accuracy or latency.
- Verify label provenance. A capture filename or an imposed delay does not establish
  that traffic is malicious. Keep test captures separate from training/augmentation.
- Never mark a person as having verified AI work unless they actually did so.

## Keep the handoff current

After meaningful code, experiment, verification, or research decisions:

1. Update the current snapshot and exact next step in `our_work/docs/RESEARCH_PROGRESS.md`.
2. Append a dated entry with changed files, decisions, actual commands/results,
   evidence locations, unresolved questions, and commit hash or "not committed".
3. Update the main README if setup, layout, or supported behavior changed; update
   `AI_README.md` only when stable scope or working agreements change.
4. Record relied-on AI contributions in `AI_AUDIT.md` according to the course format.
   Distinguish agent-run checks from human verification and leave human review pending.

Preserve earlier log entries and original evidence. Add corrections with dates.
Question-only turns need a log entry only if they change a material decision or fact.
These are session instructions, not a background process that updates files while idle.

Convention reference: [OpenAI project instruction guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
