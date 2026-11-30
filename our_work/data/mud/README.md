# MUD reproduction sample

This is a compact prepared sample from **MUD, an original IoT-AD benchmark**,
using the UNSW publisher's normal recordings and attack annotations.
It is not the authors' unreleased prepared IoT-AD training table.

Read [the full protocol, results and rerun command](../../reports/MUD_REPRODUCTION.md).
`train.csv` and `test.csv` include labels and original capture/frame provenance.
The selected PCAPs preserve those packet bytes for independent inspection.
`manifest.json` records hashes, official URLs, selection rules, attack intervals
and source workbook cells. `annotations.zip` and `attackinfo.xlsx` are the
unmodified publisher metadata. License: [MIT-0 publisher page](https://iotanalytics.unsw.edu.au/attack-data.html).

Use `python -m our_work.scripts.reproduce_mud` from the repository root to
rerun the classifier using these included files, without downloading raw data.
