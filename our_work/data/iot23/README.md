# IoT-23 excerpts for the paired packet study

Source: Sebastián García, Agustín Parmisano, and María José Erquiaga,
*IoT-23: A labeled dataset with malicious and benign IoT network traffic*,
[Zenodo record](https://doi.org/10.5281/zenodo.4743746),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
We used the [CTU v2 mirror](https://mcfp.felk.cvut.cz/publicDatasets/IoT-23-Dataset-v2/).
The packaged PCAPs are excerpts of public recordings, not full captures.
Use them as offline files; the demo does not replay traffic or run malware.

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
