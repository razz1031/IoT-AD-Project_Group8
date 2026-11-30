# IoT AD dependency compatibility report

Checked on October 17, 2026 for Group 8, CS 4371 Computer System Security.

The core dependencies below support the tested offline checks on this Mac.
They do not make every upstream workflow run unchanged. Missing prepared data,
a Windows-specific path, one neural import, and an unresolved device module
remain blockers. No paper-level performance result has been reproduced.

## Single installation file

Use `requirements.txt` at the repository root for the current offline PCAP
experiment:

```bash
python -m pip install -r requirements.txt
```

It preserves the exact 22 pins from the tested core snapshot. The other
requirements files have been consolidated into this report and removed from
the working tree. Hardware and neural dependencies are optional historical
records; they are not part of the current project installation.

All six previous files are preserved verbatim under **Archived dependency
files** below, with their SHA-256 hashes. Historical logs retain the filenames
used when those checks ran. This consolidation changes packaging and
instructions, not the tested package versions or application code.

## Scope and environment

| Item | Observed value |
| --- | --- |
| Upstream source | `Hasniuj-Zahan/IoT-anomaly-detector` |
| Commit | `482ed7f600287c487cd7685e5843bc7696c8d566` |
| Upstream commit date | June 9, 2023 |
| OS and hardware | macOS 15.4.1, Apple M1, arm64 |
| Interpreter used | Python 3.10.6, Python.org framework installation |
| Interpreter location | `/Library/Frameworks/Python.framework/Versions/3.10/bin/python3.10` |
| Tcl/Tk | 8.6; `import tkinter` succeeded |
| Test environments | Separate virtual environments under `/private/tmp/iot-ad-dependency-check-20261017/` |
| TShark | 4.6.9 from the official macOS disk image, mounted read-only for testing |

The source checkout was inspected but not edited. No physical devices were
discovered, queried, or controlled. No global Python packages were installed.
The original authors' package versions are unknown; these pins were selected
and tested during this run. The temporary environments are not a permanent
project installation; recreate `.venv` using the README when starting work.

## Core versions that passed the checks

| Dependency | Tested version | Evidence and purpose |
| --- | --- | --- |
| NumPy | 1.23.5 | Imported; fixture preparation and numerical model inputs |
| SciPy | 1.10.1 | Imported; supports scikit-learn |
| pandas | 1.5.3 | CSV creation/loading and upstream data preparation |
| scikit-learn | 1.2.2 | Upstream kNN training, random-forest fixture creation, inference, reports, and pickle roundtrip |
| Matplotlib | 3.7.5 | Imported; upstream plotting code executed with the noninteractive Agg backend |
| Seaborn | 0.12.2 | Imported; interaction script heatmap executed |
| NetworkX | 3.1 | Import required by `validation.py`; imported successfully |
| psutil | 5.9.8 | Upstream resource-monitoring calls executed |
| Scapy | 2.6.1 | Additional project tool; five real packets read/written with bytes and timestamps preserved |
| TShark | 4.6.9 | Real capture extraction returned 809 records |

The active package set is now `../requirements.txt`, copied from the original
core snapshot. The former direct-pin list and snapshot are archived below.
All three installed Python environments passed
`pip check`. The snapshots are platform-specific observations, not a claim of
compatibility on Linux, Windows, Intel Macs, or other Python versions.

Python's `os`, `csv`, `time`, `pickle`, `asyncio`, and `warnings` are standard
library modules. Do not install separate PyPI packages for these import names.
`tkinter` requires an interpreter with Tcl/Tk support. TShark is an external
executable, not a dependency provided by pip.

## What was run and what the results mean

The repeatable core verifier recorded **32 PASS**, **5 CONFIRMED_BLOCKER**, and
**3 NOT_RUN** entries. These totals include import and syntax checks; they are
not 32 scientific experiments. See `verification/core/core-results.json` and
the corresponding per-command logs.

| Check | Actual result | Interpretation |
| --- | --- | --- |
| Nine upstream Python files | All passed AST parsing | Syntax only; not proof of complete execution |
| Core imports and Tk | Passed | Imports available in this tested interpreter/environment |
| `pip check` | No broken requirements found | Installed package metadata is consistent |
| Real TShark extraction | 809 lines from `Dataset/10action1.pcap` | Actual supplied capture and original field-selection command |
| Scapy capture roundtrip | Five packet byte strings and timestamps matched | Basic real capture read/write works |
| Original `preprocess.py` | Fails at Windows-specific CSV path | TShark runs; this is an upstream portability blocker |
| Four scripts in an empty working directory | All fail on expected missing CSVs | Reproduced input blockers, not successful application runs |
| Original `trainandtest.py` with fixture | Exit 0, trains kNN and prints classification report | Synthetic dependency smoke check only |
| Original `validation.py` with fixture | Exit 0, loads a generated random-forest fixture model and predicts | Original pretrained model was unavailable |
| Original `traindeviceinteraction.py` with fixture | Exit 0, trains and executes heatmap code | Synthetic device states, not real interactions |
| Original `Rollback.py` with fixture | Exit 0, processes its log/graph demonstration | Does not demonstrate physical-device recovery |
| Original `CPUusage.py` | Exit 0 | Resource-monitoring dependency executes |
| Timestamp feature-selection check | Same selected inputs before/after timestamp-only changes in three scripts | Input invariance only, not measured anomaly accuracy |

The verification tools invoke the original scripts in temporary working
directories. Generated `pptp.csv` and `devicestate0.csv` contain clearly synthetic
data and labels. The `RandomForest_profilespingpong.pkl` used for validation was
created during the check, not supplied by the authors. Any printed synthetic
scores must not be used as IoT-AD research results. Upstream random splitting
remains unchanged; the smoke checks do not reproduce a fixed scientific split.

## Confirmed blockers in the original code

1. **Missing prepared inputs.** The source includes raw captures but no prepared
   `.csv` datasets or `.pkl` models. `trainandtest.py` and `validation.py` expect
   `pptp.csv`; interaction training and rollback expect `devicestate0.csv`.
   Validation also expects `RandomForest_profilespingpong.pkl`, different from
   the kNN output currently produced by `trainandtest.py`. The fixture checks
   supplied these explicitly; they did not reconstruct the paper's pipeline.
2. **Windows-specific preprocessing path.** The TShark command writes a local
   `10action1.csv`, but the next step opens
   `C:\\Users\\Asus\\PycharmProjects\\WemoPlug\\10action1.csv`. On this Mac the
   original script raised `FileNotFoundError` at line 15 after extraction.
3. **Interactive profile trainer.** `DeviceProfileTrain.py` uses file pickers,
   user input, and an additional `train.csv`. Its complete workflow was not run.
4. **Neural workflow.** `complexmodel.py` expects `MonIoT/MonIoT.csv` and has the
   failing import described below. Its full training/evaluation was not run.
5. **Physical-device workflow.** `DeviceStateData.py` assumes the original
   testbed, local addresses/configuration, and an unresolved `lightgovee` module.
   Installing the other packages does not establish device compatibility.

## Separate legacy neural environment

| Dependency | Tested version |
| --- | --- |
| tensorflow-macos | 2.12.0 |
| Keras | 2.12.0 |
| JAX | 0.4.23 |
| jaxlib | 0.4.23 |
| NumPy | 1.23.5 |
| scikit-learn | 1.2.2 |

The former `requirements-neural-legacy.txt` included the core pins. Its full
tested snapshot and direct list are preserved under **Archived dependency
files** below; they are no longer active installation files. This configuration is for
Apple Silicon and is not a Linux/Windows TensorFlow installation recipe.

The neural probe reproduced 17 successful unique Keras/TensorFlow imports from
the original script and one failed import:

```python
from keras.metrics.metrics import FalsePositives
```

Actual error:

```text
ModuleNotFoundError: No module named 'keras.metrics.metrics'
```

The public import below was separately tested successfully, including a metric
update that returned the expected one false positive:

```python
from keras.metrics import FalsePositives
```

No replacement was applied to the upstream script. The legacy
`keras.wrappers.scikit_learn.KerasClassifier` imported successfully and completed
one fit/predict with 16 synthetic rows and one epoch. It emitted a deprecation
warning. This supports **partial legacy compatibility**, not a successful run
of the complete ANN/RNN/CNN/AE experiments in `complexmodel.py`.

Evidence: `verification/neural-results.json`, `verification/neural-probe.log`,
and `verification/neural-public-metric.log`. The neural probe intentionally
exits 1 when reproducing the bad import, even if its synthetic training passes.

## Optional device packages

| Package | Version | Actual verification |
| --- | --- | --- |
| pywemo | 2.1.2 | Imports; `discover_devices` exists; not called |
| python-kasa | 0.5.3 | Imports; `SmartBulb` and `SmartPlug` exist; not instantiated |
| tinytuya | 1.12.0 | Imports; `OutletDevice` exists; not instantiated |
| lightgovee | Unresolved | Import fails; PyPI JSON endpoint returned HTTP 404; no corresponding module in source |

This does not prove that `lightgovee` never existed: it could be a missing local
module or a dependency distributed elsewhere. Do not substitute an unrelated
Govee package without comparing its API. Physical-device operation is untested.
The former hardware direct list and full snapshot are preserved under
**Archived dependency files** below. Evidence: `verification/hardware-results.json`
and `verification/pypi-metadata.json`.

## Interpreter comparison and installation boundaries

- Python 3.10.6 on this Mac imported Tk 8.6 and ran the checks above.
- Local Homebrew Python 3.12.14 failed `import tkinter` with
  `ModuleNotFoundError: No module named '_tkinter'`. This is a missing interpreter
  component, not proof that the numerical code cannot support Python 3.12.
- Local Python 3.14.7 was identified but no full dependency set was tested on it.
- No latest-version TensorFlow/Keras environment was tested. Do not describe the
  legacy pins as the only possible working versions.
- Wireshark was downloaded to temporary storage and mounted read-only. No system
  application, live-capture helper, or driver was installed. The README explains
  how to make a permanent TShark executable available for later work.

## Next step and audit status

The next task is to reconstruct one small, labeled baseline from the supplied
captures, explicitly defining label provenance and the train/test boundary.
Keep dependency/path repairs separate from timing-feature research changes.
No code was committed or pushed during this compatibility task.

The team should review the saved evidence and rerun the probes before recording
human verification in `AI_AUDIT.md`. Suggested entry summary: "Pinned dependencies
support core offline smoke checks; full reproduction remains blocked by missing
inputs and source issues." Suggested verification status: "partially; agent-run
evidence available, human verification pending." The existing audit file was
not changed, and no team member was marked as having verified this work.

## Primary references

- [Pinned upstream source](https://github.com/Hasniuj-Zahan/IoT-anomaly-detector/tree/482ed7f600287c487cd7685e5843bc7696c8d566)
- [Official Wireshark downloads](https://www.wireshark.org/download.html)
- [Official TShark manual](https://www.wireshark.org/docs/man-pages/tshark.html)
- [TensorFlow macOS 2.12 package](https://pypi.org/project/tensorflow-macos/2.12.0/)
- [Current Keras scikit-learn wrapper documentation](https://keras.io/api/utils/sklearn_wrappers/)

Documentation references describe the tools; the saved local checks are the
evidence for the version compatibility reported here.

## Local working copy and folder organization

On October 17, 2026, all 46 upstream files were copied into the Group 8 team
repository, then arranged under `original/` to separate them from our additions.
The authors' README is `original/README.md`; every other upstream path is
preserved relative to `original/`. Our compatibility scripts, report, and evidence live under `our_work/`.
The single active `requirements.txt`, team README, and AI audit are at the
repository root. Historical dependency lists are archived in this report.

All 46 original files retain their initial-copy SHA-256 hashes. See
[the copy manifest](../verification/source/upstream-copy-manifest.json) for source
paths, current working-copy paths, and the upstream origin commit. The separate
authors' checkout remains unchanged, and its `.git` directory was not copied.
The prior dependency results are historical results from the original checkout,
not a new scientific evaluation. Application logic has not changed.

Run commands from the team root using
`python our_work/archive/scripts/verify_environment.py --source original` and an output
directory such as `our_work/verification/local-core`. The verifier's Git revision
field describes the team workspace HEAD; the copy manifest records upstream
provenance. Put future research code and results in `our_work/`, keeping the
original baseline available for comparisons.

## Archived dependency files

Archived on October 17, 2026. These are historical records, not additional
installation files. In particular, the old neural direct list refers to a
former relative `requirements-core.txt`; recreate any optional environment
from these records deliberately rather than treating this appendix as the
current installation command. The existing probes record partial compatibility,
not verified complete neural or physical-device operation.

### requirements-core.lock.txt

SHA-256: `b6546a2b2c353841936295733fe3f8d978680a7592489a021d44441852d9add6`

```text
cloudpickle==3.1.2
contourpy==1.3.2
cycler==0.12.1
fonttools==4.65.0
joblib==1.6.0
kiwisolver==1.5.1
matplotlib==3.7.5
networkx==3.1
numpy==1.23.5
packaging==26.3
pandas==1.5.3
pillow==12.3.0
psutil==5.9.8
pyparsing==3.3.3
python-dateutil==2.9.0.post0
pytz==2026.5
scapy==2.6.1
scikit-learn==1.2.2
scipy==1.10.1
seaborn==0.12.2
six==1.17.0
threadpoolctl==3.7.0
```

### requirements-core.txt

SHA-256: `533094535e1bea04b72b4908ad978f594efe068f66469d4c1a752c45fe06f56a`

```text
# Tested on Python 3.10.6, macOS 15.4.1, Apple Silicon on 2026-10-17.
# These support the documented smoke checks, not a full paper reproduction.
numpy==1.23.5
scipy==1.10.1
pandas==1.5.3
scikit-learn==1.2.2
matplotlib==3.7.5
seaborn==0.12.2
networkx==3.1
psutil==5.9.8
scapy==2.6.1
```

### requirements-hardware-optional.lock.txt

SHA-256: `2658a169fc9dbd4f549046f07147a4913b60c04242492d394aaab299a373fe98`

```text
anyio==4.15.1
async-timeout==5.0.1
asyncclick==8.3.0.3
certifi==2026.7.22
cffi==2.1.1
charset-normalizer==3.5.2
colorama==0.4.6
cryptography==50.0.2
exceptiongroup==1.3.1
idna==3.20
ifaddr==0.2.0
lxml==6.1.3
pycparser==3.11
pycryptodome==4.0.0
pydantic==1.10.26
python-kasa==0.5.3
pywemo==2.1.2
requests==2.34.2
tinytuya==1.12.0
typing_extensions==4.16.0
urllib3==2.8.0
```

### requirements-hardware-optional.txt

SHA-256: `271e8b9b23c49c48b99a4f16eb012b40d69a6796e0f5992eec3f824e9e5df6ae`

```text
# Import/API checks only. DeviceStateData.py still needs unresolved lightgovee.
pywemo==2.1.2
python-kasa==0.5.3
tinytuya==1.12.0
```

### requirements-neural-legacy.lock.txt

SHA-256: `35ca015cb8e2fc773e7a66f2dfd707671aed8d8fdca72a8a662c1b2b36eab405`

```text
absl-py==2.5.1
astunparse==1.6.3
certifi==2026.7.22
cffi==2.1.1
charset-normalizer==3.5.2
cloudpickle==3.1.2
contourpy==1.3.2
cryptography==50.0.2
cycler==0.12.1
flatbuffers==25.12.19
fonttools==4.65.0
gast==0.4.0
google-auth==2.62.0
google-auth-oauthlib==1.0.0
google-pasta==0.2.0
grpcio==1.84.0
h5py==3.16.0
idna==3.20
jax==0.4.23
jaxlib==0.4.23
joblib==1.6.0
keras==2.12.0
kiwisolver==1.5.1
libclang==18.1.1
Markdown==3.10.3
MarkupSafe==3.0.4
matplotlib==3.7.5
ml_dtypes==0.5.4
networkx==3.1
numpy==1.23.5
oauthlib==4.0.0
opt_einsum==3.4.0
packaging==26.3
pandas==1.5.3
pillow==12.3.0
protobuf==4.25.9
psutil==5.9.8
pyasn1==0.6.4
pyasn1_modules==0.4.2
pycparser==3.11
pyparsing==3.3.3
python-dateutil==2.9.0.post0
pytz==2026.5
requests==2.34.2
requests-oauthlib==2.0.0
scapy==2.6.1
scikit-learn==1.2.2
scipy==1.10.1
seaborn==0.12.2
six==1.17.0
tensorboard==2.12.3
tensorboard-data-server==0.7.2
tensorflow-estimator==2.12.0
tensorflow-macos==2.12.0
termcolor==3.3.0
threadpoolctl==3.7.0
typing_extensions==4.16.0
urllib3==2.8.0
Werkzeug==3.1.9
wrapt==1.14.2
```

### requirements-neural-legacy.txt

SHA-256: `59354287e9a7d85860ad049f9af693bf43fdb0700b20fa93f5ec9f75297bad0a`

```text
-r requirements-core.txt
# Tested legacy KerasClassifier imports and a small synthetic fit on Apple Silicon.
# complexmodel.py still has an invalid keras.metrics.metrics import and missing data.
tensorflow-macos==2.12.0
keras==2.12.0
jax==0.4.23
jaxlib==0.4.23
```

