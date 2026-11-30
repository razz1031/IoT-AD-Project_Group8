# IoT experiment commands

Run these from the project folder. Each detector command creates the modified
recording, checks the edit, then compares predictions with the original.

## Set up the terminal

```bash
cd "/Users/rojanregmi/Desktop/Security/4371/IoT-AD-Project_Group8"
source .venv-presentation/bin/activate
export PATH="/opt/homebrew/bin:$PATH"
MODEL=author-random-forest
run_test() {
  python -m our_work.scripts.trainandtest \
    --model "$MODEL" --test "$1" --delay-ms "${2:-100}" \
    --tshark /opt/homebrew/bin/tshark \
    --output-dir "our_work/outputs/paired_study/manual-$MODEL-$1-${2:-100}" --overwrite
}
```

## Run each test separately

```bash
run_test delay 100       # Add 100 ms to each packet gap and test it
run_test length          # Add one byte and test it
run_test drop            # Remove every tenth packet and test it
run_test duplicate       # Repeat every tenth packet and test it
run_test tcp-flags       # Set TCP flags to RST and test it
run_test combined-all    # Apply all five changes to one recording and test it
run_test delay 1000      # Change the extra delay to one second and test again
```

To repeat all six with kNN, change the model and run the six commands again:

```bash

cd "/Users/rojanregmi/Desktop/Security/4371/IoT-AD-Project_Group8"
source .venv-presentation/bin/activate
export PATH="/opt/homebrew/bin:$PATH"
MODEL=author-knn
run_test() {
  python -m our_work.scripts.trainandtest \
    --model "$MODEL" --test "$1" --delay-ms "${2:-100}" \
    --tshark /opt/homebrew/bin/tshark \
    --output-dir "our_work/outputs/paired_study/manual-$MODEL-$1-${2:-100}" --overwrite
}

```

## Modify a recording without running detection

```bash
python -m our_work.scripts.pcap_modifier \
  --input our_work/data/iot23/21-1.pcap --test delay --delay-ms 100 \
  --output-dir our_work/outputs/pcap_disturbances/delay-only --overwrite
```

Change `100` to `1000` for one second. Use `run_test delay 1000` afterward to
recreate and evaluate that setting. The modifier command alone reports edits.
`run_test` prints malicious packets caught, misses, false alarms, and prediction
changes. It evaluates both held-out recordings. Add `--test-capture 21-1` inside
the function for only the 509-packet recording.

## Refresh the presentation and verify the saved results
Skip the last server command if the local page is already running.

```bash
for MODEL in author-knn author-random-forest; do
  OUTPUT=presentation-knn
  if [ "$MODEL" = author-random-forest ]; then OUTPUT=presentation-forest; fi
  python -m our_work.scripts.trainandtest --model "$MODEL" \
    --include-combined-all --tshark /opt/homebrew/bin/tshark \
    --output-dir "our_work/outputs/$OUTPUT" --overwrite
  cmp "our_work/outputs/$OUTPUT/results.json" "our_work/verification/all-five-$MODEL.json"
done
python -m unittest discover -s our_work/tests -v
python -m http.server 8765 --bind 127.0.0.1 --directory our_work
```

A successful `cmp` prints nothing. Tests should report `Ran 11 tests` and `OK`.
Keep the server terminal open, visit
<http://127.0.0.1:8765/presentation/local_results.html>, and click **Reload results**.
If the server is already running, use that page. Press Ctrl+C to stop a server.

The all-five order is delay, padding, RST, dropping, then duplication. Dropped
packets leave the comparison set, and duplicates are scored once per source
packet. The default saved results use 100 ms delay and the settings above.
