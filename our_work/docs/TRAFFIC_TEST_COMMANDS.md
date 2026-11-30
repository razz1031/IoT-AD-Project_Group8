# IoT-23 traffic-edit commands

These commands run the separate IoT-23 study. For the original-paper MUD
replication, use [the main test guide](../../TEST_COMMANDS.md). Run from the
repository root with your Python environment active.

## Five individual traffic edits

These commands use the separate IoT-23 data. Set the TShark path for your machine.
Define the helper once:

```bash
MODEL=author-random-forest
run_test() {
  python -m our_work.scripts.trainandtest \
    --model "$MODEL" --test "$1" --delay-ms "${2:-100}" \
    --tshark /opt/homebrew/bin/tshark \
    --output-dir "our_work/outputs/paired_study/manual-$MODEL-$1-${2:-100}" \
    --overwrite
}
```

Then choose a test:

```bash
run_test delay 100       # Add 100 ms to each packet gap
run_test length          # Add one byte of padding
run_test drop            # Remove every tenth packet
run_test duplicate       # Repeat every tenth packet
run_test tcp-flags       # Set TCP flags to RST
run_test combined-all    # Apply all five edits
```

Each call creates an edited copy, checks the change, and compares its predictions
with those of the original recording. The same fitted model evaluates both.
The all-five order is delay, padding, RST, dropping, then duplication. Each
surviving original packet is compared once, even if it was duplicated.

Change the extra gap delay to one second:

```bash
run_test delay 1000
```

Use the same helper with the authors' kNN trainer:

```bash
MODEL=author-knn
run_test length
```

## Modify a file without evaluating it

```bash
python -m our_work.scripts.pcap_modifier \
  --input our_work/data/iot23/21-1.pcap \
  --test delay --delay-ms 100 \
  --output-dir our_work/outputs/pcap_disturbances/delay-only --overwrite
```

This command edits a copy only. It does not run a detector or establish that
any packet is malicious. Use `run_test` to regenerate and evaluate a condition.

## Repeat both complete suites

```bash
for model in author-knn author-random-forest; do
  output=presentation-knn
  if [ "$model" = author-random-forest ]; then output=presentation-forest; fi
  python -m our_work.scripts.trainandtest \
    --model "$model" --include-combined-all \
    --tshark /opt/homebrew/bin/tshark \
    --output-dir "our_work/outputs/$output" --overwrite
  cmp "our_work/outputs/$output/results.json" \
    "our_work/verification/iot23/all-five-$model.json"
done
```

A successful `cmp` prints nothing. These runs provide the saved files used by
the optional IoT-23 results page.

## Optional results page

```bash
python -m http.server 8765 --bind 127.0.0.1 --directory our_work
```

Open <http://127.0.0.1:8765/presentation/local_results.html> and select
**Reload results** after an experiment. This page shows the IoT-23 comparison;
it does not display the MUD benchmark. Stop the server with Ctrl+C.

## Tests

```bash
python -m unittest discover -s our_work/tests -v
```

The current suite has eight packet-modifier tests. The removed reference demo
had three additional tests; its older eleven-test records remain historical.
