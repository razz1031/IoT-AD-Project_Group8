# Run the MUD test

## 1. Open the project

On the current Mac:

```bash
cd "/Users/rojanregmi/Desktop/Security/4371/IoT-AD-Project_Group8"
source .venv-presentation/bin/activate
```

For a different computer, follow [the setup instructions](README.md#setup).

## 2. Run the test

```bash
python -m our_work.scripts.reproduce_mud
```

This runs the authors' kNN trainer with our included MUD sample.
It uses 600 packets for training and checks 800 separate test packets.
The data files are [train.csv](our_work/data/mud/train.csv) and
[test.csv](our_work/data/mud/test.csv).

Expected output:

```text
MUD test results
Training packets used: 600
Test packets: 800
Attack packets caught: 400 / 400
Attack packets missed: 0
Normal packets accepted: 400 / 400
False alarms: 0
Accuracy: 100.00%
Scope: two devices and TCP SYN requests.
```

A false alarm means a normal packet was wrongly called an attack.
This result is for our small sample, not the full published benchmark.
The [report](our_work/reports/MUD_REPRODUCTION.md) explains the data and limits.

## 3. Find the output

The run saves its files in `our_work/outputs/pcap_extraction/mud/run/`:

- `results.json`: counts, scores and detailed checks.
- `test-predictions.csv`: the answer for each test packet.
- `original-trainer.log`: the authors' script output.
- `KNeighbor_profilesMonIoT.pkl`: the trained model. Its name is hardcoded by
  the original script; this run uses MUD data.

To compare the result with our saved run:

```bash
cmp our_work/outputs/pcap_extraction/mud/run/results.json \
    our_work/verification/mud/mud-replication-results-2026-11-30.json
```

No output means the two reports match exactly.

## Other commands

- [Five traffic edits on IoT-23](our_work/docs/TRAFFIC_TEST_COMMANDS.md).
- [Rebuild the MUD sample](our_work/reports/MUD_REPRODUCTION.md#rebuild-the-sample-from-raw-publisher-recordings).

Run the eight packet-edit checks:

```bash
python -m unittest discover -s our_work/tests -v
```
