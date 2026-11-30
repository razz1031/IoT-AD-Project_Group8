# Earlier checks

These files explain earlier investigations and are not required for either
current experiment. Start with the [main README](../../README.md).

| File | Earlier purpose |
| --- | --- |
| `scripts/reproduce_author_testbed.py` | Device-profile classification on three supplied recordings, including the unlabeled-capture diagnostic |
| `scripts/verify_environment.py` | Initial import, syntax and compatibility checks |
| `scripts/verify_neural.py` | Legacy neural imports and a small synthetic fit |
| `scripts/verify_hardware_imports.py` | Device-library imports and API names; no physical-device test |
| `presentation/Group_8_IoT_AD_Final_Demo.pptx` | Earlier slides that predate the current MUD result |

The Govee reference-demo runner and detector were removed. Their saved reports
remain in `../verification/` as historical evidence. Use the active experiment
commands to reproduce the current results.

The archived device-only run can still be invoked from the repository root:

```bash
python -m our_work.archive.scripts.reproduce_author_testbed
```

Its 98.53% score identifies devices and must not be presented as anomaly accuracy.
