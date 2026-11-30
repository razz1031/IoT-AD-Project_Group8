# IoT-23 excerpts for the paired packet study

Source: Sebastián García, Agustín Parmisano, and María José Erquiaga,
*IoT-23: A labeled dataset with malicious and benign IoT network traffic*,
[Zenodo record](https://doi.org/10.5281/zenodo.4743746),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
We used the [CTU v2 mirror](https://mcfp.felk.cvut.cz/publicDatasets/IoT-23-Dataset-v2/).
The packaged PCAPs are excerpts of public recordings, not full captures.
Use them as offline files; the demo does not replay traffic or run malware.

## Where our data came from

Our main training and testing data came from **IoT-23**, a public collection of
normal and malware-related IoT network recordings. The traffic was collected
by the Stratosphere Laboratory at Czech Technical University in Prague, Czech
Republic. We obtained the source recordings from the CTU v2 mirror linked above
and selected small excerpts for this project. We did not collect these recordings
from our own physical devices.

The four excerpts in this folder are:

- **Training pool:** Torii `20-1.pcap` (501 packets) and Philips Hue `4-1.pcap`
  (500 packets), giving 1,001 packets. The final released-script kNN and rebuilt
  Random Forest each use 750 training rows selected by the documented seeded split.
- **Held-out testing:** Torii `21-1.pcap` (509 packets: 500 malicious and 9 normal)
  and Somfy `7-3.pcap` (500 normal packets). Together these provide the **1,009
  test packets: 500 malicious and 509 normal** used in our detection tables.

The benign/malicious labels come from the published dataset's flow labels or
benign-capture documentation, as detailed in the table below. Adding a delay or
padding does not create those labels. We retain each source packet's existing
label when comparing its original and modified copies.

## How this differs from the original paper's data

The IoT-AD paper evaluated **MUD, Mon(IoT)r, PingPong, and the authors' own
12-device smart-home testbed**. IoT-23 is our replacement dataset for the adapted
labeled experiment; it is not one of the evaluation datasets listed in the paper.
See [Section V-A and Table III](https://arxiv.org/html/2306.06764v1).

We also used recordings released in the
[authors' repository](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector):
`10action1.pcap` for extraction and prediction-sensitivity checks, and
`Govee.pcap` for the earlier reference-comparison prototype. Those recordings
had no trusted benign/malicious labels in this project, so they do not supply
our accuracy or false-alarm counts. The unavailable original prepared training
CSV and fitted validation model required new fits on the labeled IoT-23 excerpts.
[Adaptation and results](../../reports/FINAL_REPORT.md#how-the-final-study-relates-to-the-proposal)

## Excerpts and label sources

| Split | Mirror scenario | Benign | Malicious | Label source |
| --- | --- | ---: | ---: | --- |
| Train | [20-1: Torii](https://mcfp.felk.cvut.cz/publicDatasets/IoT-23-Dataset-v2/CTU-IoT-Malware-Capture-20-1/) | 1 | 500 | Expert Zeek flow log |
| Train | [4-1: Philips Hue](https://mcfp.felk.cvut.cz/publicDatasets/IoT-23-Dataset-v2/CTU-Honeypot-Capture-4-1/) | 500 | 0 | Expert Zeek flow log |
| Test | [21-1: Torii](https://mcfp.felk.cvut.cz/publicDatasets/IoT-23-Dataset-v2/CTU-IoT-Malware-Capture-21-1/) | 9 | 500 | Expert Zeek flow log |
| Test | [7-3: Somfy](https://mcfp.felk.cvut.cz/publicDatasets/IoT-23-Dataset-v2/CTU-Honeypot-Capture-7-3/) | 500 | 0 | Publisher documents a benign capture; no usable flow-label column |

For the first three scenarios use the dated root file ending in
`.labeled`, rather than an unlabeled v2 `bro/` log. Each adjacent JSON
records the input and excerpt SHA-256, input selection counts, source frame
number, inherited class, and flow ID when available. It is aligned with
the excerpt's frame order. Downloading the complete sources is unnecessary
for the demo. To independently regenerate one excerpt after downloading
its raw PCAP and expert label file:

```bash
python -m our_work.scripts.prepare_iot23 raw-21-1.pcap rebuilt-21-1.pcap \
  --labels raw-21-1.labeled
```

For 7-3 only, use `--benign-capture` in place of `--labels ...`.
The preparer retains IPv4/TCP frames with complete features. It matches
the bidirectional endpoint tuple and the Zeek flow interval (1 μs tolerance)
and excludes ambiguous and unmatched frames when flow labels are required.
It takes up to 500 evenly spaced frames per class per capture, preserving
capture order. These packet labels inherit the connection or capture label;
they are not independent observations or individual proofs of malicious content.
