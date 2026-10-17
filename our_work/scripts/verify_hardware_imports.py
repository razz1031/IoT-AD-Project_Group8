#!/usr/bin/env python3
"""Check imports/API presence only. Never discover, read, or control devices."""
import argparse
import importlib
import importlib.metadata
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
checks = []
for distribution, module_name, attributes in [
    ('pywemo', 'pywemo', ['discover_devices']),
    ('python-kasa', 'kasa', ['SmartBulb', 'SmartPlug']),
    ('tinytuya', 'tinytuya', ['OutletDevice']),
]:
    try:
        module = importlib.import_module(module_name)
        present = {attribute: hasattr(module, attribute) for attribute in attributes}
        checks.append({'name': distribution, 'version': importlib.metadata.version(distribution),
                       'status': 'PASS' if all(present.values()) else 'FAIL',
                       'api_names': present})
    except Exception as exc:
        checks.append({'name': distribution, 'status': 'FAIL', 'error': repr(exc)})
try:
    importlib.import_module('lightgovee')
    checks.append({'name': 'lightgovee', 'status': 'PASS'})
except ModuleNotFoundError as exc:
    checks.append({'name': 'lightgovee', 'status': 'CONFIRMED_BLOCKER', 'error': repr(exc)})
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps({'python': sys.version, 'checks': checks,
    'scope': 'Imports and API names only; no device communication or compatibility claim.'},
    indent=2) + '\n')
for check in checks:
    print(check)
raise SystemExit(1 if any(check['status'] == 'FAIL' for check in checks) else 0)
