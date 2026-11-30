# IoT-AD — Group 8

We tested a machine-learning detector using saved IoT network traffic.
The main experiment uses MUD, one of the datasets used in the original paper.
It checks whether the authors' kNN model can tell selected attack packets
from normal packets.

## Setup

Use Python 3.10. For a new installation:

```bash
git clone https://github.com/razz1031/IoT-AD-Project_Group8.git
cd IoT-AD-Project_Group8
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On the existing Mac setup, activate `.venv-presentation` instead of `.venv`.

## Run the MUD replication

```bash
python -m our_work.scripts.reproduce_mud
```

The training and test files are already included. The command trains the
model, checks the separate test packets, and prints the result.

Our test result was **400 attack packets caught, none missed, and no false
alarms on 400 normal packets**. That is 100% on this small sample.

This sample covers two devices and TCP SYN attack requests. Its attack patterns
also appear in training. It does not reproduce the full paper's experiment or
prove that the model handles new attack types.

[Step-by-step commands and expected output](TEST_COMMANDS.md) ·
[Data sources, method and comparison with the paper](our_work/reports/MUD_REPRODUCTION.md)

## Run the traffic-edit study

We also tested what happens after changing packet timing, size, count or TCP
flags. That is a separate experiment using IoT-23 data. It needs TShark.

[Run the five edits or the combined test](our_work/docs/TRAFFIC_TEST_COMMANDS.md) ·
[Read what changed](our_work/reports/FINAL_REPORT.md)

## Find a file

- [Code guide](our_work/README.md): what each script does.
- [Data](our_work/data/): the recordings, prepared tables and labels we use.
- [Reports](our_work/reports/): methods, findings and limitations.
- [Saved results](our_work/verification/): outputs and checks from our runs.
- [Archive](our_work/archive/): earlier checks that are no longer part of the main run.
- [AI audit](AI_AUDIT.md): contributions and actual human verification.

The authors' code remains in `original/`. Our additions are in `our_work/`.
Human review of the latest MUD result is still pending.

## Tests

```bash
python -m unittest discover -s our_work/tests -v
```

The eight tests check that the packet edits work as intended.

## Research references

- **Paper studied:** Zahan et al., *IoT-AD: A Framework to Detect Anomalies Among
  Interconnected IoT Devices*. [Paper](https://arxiv.org/abs/2306.06764) ·
  [Authors' code](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector).
- **Earlier work:** Trimananda et al., *Packet-Level Signatures for Smart Home
  Devices* (NDSS 2020), also called PingPong. IoT-AD cites this work and uses its
  dataset. [Publication](https://www.ndss-symposium.org/ndss-paper/packet-level-signatures-for-smart-home-devices/).
- **Later work:** Worae and Mastorakis, *Hiding in Plain Sight: An IoT Traffic
  Camouflage Framework for Enhanced Privacy* (2025 preprint). It reuses IoT-AD
  traces for privacy experiments; it does not reproduce IoT-AD's detector.
  [Paper](https://arxiv.org/html/2501.15395v1).
