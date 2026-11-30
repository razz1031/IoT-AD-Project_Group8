# What each file does

Start with `scripts/reproduce_mud.py`. Its `main()` function shows the run in
order: read the data, check it, train the authors' model, test it, and save the
answers. The smaller functions below it handle each step.

## Main MUD test

- **`scripts/reproduce_mud.py`** runs the experiment and prints the result.
- **`data/mud/train.csv`** contains the training examples and their labels.
- **`data/mud/test.csv`** contains separate packets used to check the model.
- **`scripts/prepare_mud.py`** builds these tables from the publisher's data.
  You do not need to run it when using the included sample.
- **`reports/MUD_REPRODUCTION.md`** explains where the data came from and what
  our result does and does not show.

## Traffic-edit experiment

- **`scripts/pcap_modifier.py`** makes a changed copy of a recording.
- **`scripts/trainandtest.py`** compares the detector's answers before and after
  the change, using the IoT-23 data.
- **`scripts/verify_disturbances.py`** checks that the requested edit happened.
- **`scripts/prepare_iot23.py`** prepares packets and their published labels.

## Shared helpers

- **`scripts/author_models.py`** connects our code to the original kNN trainer,
  provides the Random Forest version, and handles TCP flag values.
- **`scripts/evaluation.py`** counts correct answers, misses and false alarms.
- **`notebooks/pcap_extraction.ipynb`** converts a recording into packet columns.

[Run commands](../TEST_COMMANDS.md) · [Full project guide](../README.md)

Detailed notes are in `docs/`, saved results in `verification/`, and older work
in `archive/`. None of those folders contains an extra required startup step.
