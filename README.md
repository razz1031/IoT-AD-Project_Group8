# IoT-AD Project — Group 8

CS 4371 Computer System Security · Fall 2026

This repository is our group project on **IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices** (Zahan et al., *IEEE Internet of Things Journal*, 2024). We ran the authors' released detector on one of the paper's own datasets, then tested how it reacts when network traffic is changed in small, controlled ways.

**Team:** Aiden Salinas (Reviewer) · Raj Shrestha (Archaeologist) · Devin Suskic (Student Researcher) · Rojan Regmi (Reproducibility Checker) · Jamie Jones (Quanta Correspondent)

## Intro: What was interesting, what we learned, how it applies to our class

Smart-home devices trigger each other, so one faulty or hacked device can set off a chain of bad actions. IoT-AD tries to catch these anomalies by learning what each device's network traffic normally looks like. What interested us was how much the detector depends on a few packet fields: the TCP port, the packet length and the TCP flags. Changing one byte or one flag was enough to change its answers.

How it connects to the course:

- **Network security and the TCP/IP stack:** the detector reads transport-layer fields (ports, TCP flags) and packet sizes. Our edits change exactly those fields, plus timing and delivery.
- **Intrusion and anomaly detection:** we measured caught attacks, missed attacks and false alarms, the same trade-offs any IDS faces.
- **Evasion:** small edits to the fields a detector reads can let attacks slip past it. That's a realistic concern for packet-level detectors.
- **Packet filtering at a gateway:** a smart-home hub that blocks devices based on these alerts needs low false alarms, or it will block normal devices.

## How to Clone and Set Up the Repo

You need **Python 3.10**. TShark is only needed for the IoT-23 traffic-edit study.

1. Clone the repository and move into it:

   ```bash
   git clone https://github.com/razz1031/IoT-AD-Project_Group8.git
   cd IoT-AD-Project_Group8
   ```

2. Create and activate a virtual environment:

   ```bash
   python3.10 -m venv .venv
   source .venv/bin/activate        # Mac/Linux
   source .venv/Scripts/activate    # Git Bash on Windows
   ```

3. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. (Only for the traffic-edit study) Install TShark, which comes with Wireshark:

   ```bash
   brew install wireshark           # Mac with Homebrew
   tshark --version
   ```

   On Windows or Linux, install [Wireshark](https://www.wireshark.org/download.html) and make sure `tshark` is on your PATH.

All the data needed to run both experiments is already in the repository. Nothing needs to be downloaded.

## How to Run

Run every command from the repository root with the virtual environment active.

**1. MUD replication (main experiment):**

```bash
python -m our_work.scripts.reproduce_mud
```

It trains the authors' kNN model on the included MUD sample and prints the results. Expected output and a check against our saved run are in [TEST_COMMANDS.md](TEST_COMMANDS.md).

**2. IoT-23 traffic-edit study:** runs all five edits plus the combined test for both models, then compares with our saved results. Use `which tshark` to find your TShark path.

```bash
for model in author-knn author-random-forest; do
  python -m our_work.scripts.trainandtest --model "$model" --include-combined-all \
    --tshark "$(which tshark)" --output-dir "our_work/outputs/check-$model" --overwrite
  cmp "our_work/outputs/check-$model/results.json" \
      "our_work/verification/iot23/all-five-$model.json" && echo "$model matches"
done
```

To run one edit at a time, or change the delay, see [TRAFFIC_TEST_COMMANDS.md](our_work/docs/TRAFFIC_TEST_COMMANDS.md).

**3. Unit tests** (8 tests that check each packet edit works):

```bash
python -m unittest discover -s our_work/tests -v
```

**4. Optional results page** for the IoT-23 study (after step 2, using output folders `presentation-knn` and `presentation-forest` as shown in [TRAFFIC_TEST_COMMANDS.md](our_work/docs/TRAFFIC_TEST_COMMANDS.md#repeat-both-complete-suites)):

```bash
python -m http.server 8765 --bind 127.0.0.1 --directory our_work
```

Then open <http://127.0.0.1:8765/presentation/local_results.html>.

## Overview of the Paper

IoT-AD runs on a smart-home controller (hub) and works in five steps: it monitors device traffic, groups packets into events, checks each event against learned packet "signatures," validates whether one device had a real reason to trigger another, and **rolls back** affected devices to their last stable state when an anomaly is found. The rollback step is what sets it apart from detection-only systems.

The authors tested it on public datasets (MUD, Mon(IoT)r, PingPong) and a 12-device apartment testbed. They report accuracy, precision and F1 above 90%, detection in about 2 ms, and rollback in under 2 ms. Compared with neural-network detectors, IoT-AD was 1–3% less accurate but used 22–63% less memory and 39–62% less CPU.

The released code includes the training scripts but not the prepared training data or the trained model, so we could not run the exact published pipeline. We rebuilt the models with the authors' own scripts instead.

## Related Works

**Earlier work:** R. Trimananda, J. Varmarken, A. Markopoulou and B. Demsky, "Packet-Level Signatures for Smart Home Devices," NDSS 2020 ("PingPong"). [Paper](https://www.ndss-symposium.org/ndss-paper/packet-level-signatures-for-smart-home-devices/)

- PingPong identifies smart-home device events from the lengths and directions of their packets.
- **Relation to IoT-AD:** IoT-AD cites PingPong and uses its dataset in its evaluation. IoT-AD extends the signature idea with interaction checks and rollback.

**Later work:** D. A. Worae and S. Mastorakis, "Hiding in Plain Sight: An IoT Traffic Camouflage Framework for Enhanced Privacy," 2025 preprint. [Paper](https://arxiv.org/html/2501.15395v1)

- This paper adds padding and delays to IoT traffic so attackers can't tell which device or activity it came from.
- **Relation to IoT-AD:** it cites IoT-AD (reference [39]) and uses IoT-AD's packet traces as one of its three evaluation datasets. It reuses IoT-AD's data, not its detector.
- **Relation to our project:** padding and delay are two of the same edits we tested, used there for privacy instead of evasion.

Raj verified both citation relationships (AI audit entries 10 and 14).

## Experiment Setup + Goals

**Goals**

1. Run the authors' released detector on one of the paper's original datasets.
2. Find out how the detector reacts when traffic is changed: delayed, padded, dropped, duplicated or given different TCP flags.
3. Compare the authors' kNN model with a Random Forest built from their released code.
4. Make every result reproducible from this repository.

**Setup**

| | MUD replication | IoT-23 traffic-edit study |
|---|---|---|
| Data | UNSW MUD attack dataset, one of the paper's benchmarks | IoT-23 public dataset (Stratosphere Lab, CTU Prague) |
| Devices | WEMO power switch, Samsung camera | Torii malware, Philips Hue, Somfy |
| Training | 800-packet pool (600 used for fitting) | 1,001-packet pool (750 used for fitting) |
| Test | 800 separate packets: 400 attack, 400 normal | 1,009 separate packets: 500 malicious, 509 normal |
| Models | Authors' kNN (k = 5) | Authors' kNN and a Random Forest from their released code |
| Features | First TCP port, packet length, TCP flags | Same three |
| Labels | Publisher's attack annotations (TCP SYN attacks) | Dataset's published flow labels |

In the traffic-edit study, each model is trained once and then kept fixed. Only the traffic changes, so any difference in its answers comes from the edit. The five edits are:

- **Delay:** add 100 ms between packets
- **Length:** add one byte to each packet
- **Drop:** remove every 10th packet
- **Duplicate:** repeat every 10th packet
- **TCP flags:** set the flags to RST (reset)

A sixth test applies all five to the same recording.

## Results

### MUD replication

| Outcome on the 800 test packets | Count |
|---|---|
| Attack packets caught | 400 / 400 |
| Attack packets missed | 0 |
| Normal packets accepted | 400 / 400 |
| False alarms | 0 |

- The authors' kNN scored **100%** on our sample. The paper's Figure 7 shows about **91%** for kNN on MUD.
- Our sample is much narrower than the paper's: two devices and one attack type (TCP SYN requests). The 400 attack packets have only two distinct feature patterns, and both appear in training.
- k = 1, 3, 5, 7 and 9 all gave the same 100%.
- So the result shows the released kNN works on a real benchmark, not that it would catch new kinds of attacks.

Full method and data sources: [MUD_REPRODUCTION.md](our_work/reports/MUD_REPRODUCTION.md)

### IoT-23 traffic-edit study

Caught / missed / false alarms on the 1,009 test packets:

| Test | Random Forest | Decisions changed | kNN | Decisions changed |
|---|---|---|---|---|
| Clean (no edit) | 499 / 1 / 238 (76.3% accuracy) | – | 267 / 233 / 413 (36.0% accuracy) | – |
| Delay +100 ms | 499 / 1 / 238 | 0 | 267 / 233 / 413 | 0 |
| +1 byte | 499 / 1 / 238 | 0 | 500 / 0 / 500 | 320 |
| Drop every 10th* | 449 / 1 / 212 | 0 | 239 / 211 / 373 | 0 |
| Duplicate every 10th | 499 / 1 / 238 | 0 | 267 / 233 / 413 | 0 |
| TCP flags → RST | 475 / 25 / 238 | 24 | 267 / 233 / 413 | 0 |
| All five combined* | 429 / 21 / 212 | 20 | 450 / 0 / 450 | 288 |

\* Compared on the 909 packets left after dropping. Before the edit, those packets scored 449 / 1 / 212 (Random Forest) and 239 / 211 / 373 (kNN).

- **Delay, drop and duplicate changed nothing.** The models never read timing, so they can't see these edits. That doesn't mean they detected them.
- **One extra byte broke kNN.** It flagged every attack, but also 500 of 509 normal packets. Its accuracy went up to 50.4% only because it called almost everything an attack.
- **The RST flag got past the Random Forest.** It missed 24 more attacks.
- **The two models have opposite weak spots** even though they use the same three features.
- **Both models made many mistakes before any edits.** All 238 of the Random Forest's false alarms came from the Somfy recording, a normal device it never saw in training.

Full findings: [FINAL_REPORT.md](our_work/reports/FINAL_REPORT.md)

### Verification

- Rojan, Raj and Jamie each reran the traffic-edit study on their own machines, and the result files matched our saved results byte for byte (audit entries 30, 33, 35 and 37).
- Devin reproduced the first version of the study the same way (entry 13).
- TShark checked that every edit was actually written into the saved packet files.
- The authors' own validation script agreed with our rebuilt Random Forest on all 1,009 clean and 1,009 RST-edited packets.

## What Works and What Doesn't

**Works**

- One-command MUD replication using the included data
- All five traffic edits and the combined test, for both models
- Automatic check of each edit with TShark
- Unit tests for the packet editor
- Comparison of new runs against our saved results
- Optional local results page for the IoT-23 study

**Does not work or was not tested**

- The paper's full published pipeline: its prepared training data and trained model were never released
- Interaction validation and rollback, the part of IoT-AD after detection
- Live traffic or real devices: everything runs offline on recorded packets
- The authors' neural-network comparison models and live device-control code (some of their dependencies are missing or no longer install)

## Conclusion

The authors' released kNN worked on a real benchmark from the paper, catching all 400 attack packets in our MUD sample with no false alarms. That sample was narrow, so it doesn't match the paper's broader ~91% benchmark or show the model can handle new attacks.

The traffic-edit study showed the detector's main weakness: it only sees what its three features measure. Timing changes were invisible, while one byte or one TCP flag was enough to flip its answers, and which edit worked depended on the model. For a smart-home hub that blocks devices based on these alerts, both false alarms and missed attacks matter.

### What did not go well

- The release had no prepared training data or trained model, so we had to rebuild both and could not reproduce the paper's exact numbers.
- Our first AI-assisted plan changed the research question to building a new timing detector. We caught it by checking against our proposal (audit entry 2).
- The first padding code added a byte but didn't update the length stored in the file, so the detector never saw the change. TShark caught it (audit entry 12).
- The released field named `DestinationPort` actually holds the source port. We kept it for compatibility and documented it.
- Finding trustworthy labels took a long time. A file name or a traffic edit doesn't prove a packet is malicious, so we used only published labels.
- Some original dependencies didn't install or import, such as the neural-network packages and the device-control module.

### Lessons learned

- Check AI suggestions against the original plan before acting on them.
- Check the saved output, not just the code that wrote it.
- Report missed attacks and false alarms, not just accuracy. Accuracy can go up while a detector gets worse.
- Keep the model fixed when testing changes, so the results show the effect of the change alone.
- Have a second person rerun the experiment on a different machine.

## Future Work

- Add timing and flow-level features, then rerun the same edits to see whether delays become visible.
- Test more attack types and devices from MUD and the other datasets in the paper.
- Build a working version of the interaction-validation and rollback steps.
- Test on live traffic through a real smart-home gateway.

## Repository Layout

```text
IoT-AD-Project_Group8/
├── README.md               This file
├── TEST_COMMANDS.md        MUD run steps and expected output
├── AI_AUDIT.md             Log of AI use and how we verified it
├── requirements.txt        Python packages
├── original/               Authors' code and dataset (unchanged)
└── our_work/
    ├── README.md           What each script does
    ├── scripts/            Our experiment code
    ├── tests/              Unit tests
    ├── data/               MUD and IoT-23 samples with labels
    ├── reports/            MUD and traffic-edit reports
    ├── verification/       Saved results and logs from our runs
    ├── docs/               Detailed commands and research notes
    ├── notebooks/          Packet-extraction notebook
    ├── presentation/       Local results page
    └── archive/            Earlier checks no longer part of the main runs
```

## AI Use

AI tools were required for this project. Every AI output we relied on is logged in [AI_AUDIT.md](AI_AUDIT.md), with the model used, what it produced, and how a team member checked it.

## References

- H. Zahan, M. W. Al Azad, I. Ali and S. Mastorakis, "IoT-AD: A Framework to Detect Anomalies Among Interconnected IoT Devices," *IEEE Internet of Things Journal*, 11(1), 478–489, 2024. [DOI](https://doi.org/10.1109/JIOT.2023.3285714) · [Preprint](https://arxiv.org/abs/2306.06764) · [Authors' code](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector)
- R. Trimananda, J. Varmarken, A. Markopoulou and B. Demsky, "Packet-Level Signatures for Smart Home Devices," NDSS 2020. [Paper](https://www.ndss-symposium.org/ndss-paper/packet-level-signatures-for-smart-home-devices/)
- D. A. Worae and S. Mastorakis, "Hiding in Plain Sight: An IoT Traffic Camouflage Framework for Enhanced Privacy," 2025. [Preprint](https://arxiv.org/html/2501.15395v1)
- S. García, A. Parmisano and M. J. Erquiaga, "IoT-23: A labeled dataset with malicious and benign IoT network traffic," 2020. [Zenodo](https://doi.org/10.5281/zenodo.4743746)
- UNSW IoT Analytics, MUD attack dataset. [Data page](https://iotanalytics.unsw.edu.au/attack-data.html)
