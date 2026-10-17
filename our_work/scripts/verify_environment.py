#!/usr/bin/env python3
"""Check dependencies and upstream scripts without contacting physical devices.

Synthetic labels below are fixtures for dependency checks. They are not research
ground truth, and their scores must not be reported as IoT-AD detection results.
"""
import argparse
import ast
import importlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--tshark', default='tshark')
    args = parser.parse_args()
    source = args.source.resolve()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    checks = []

    def record(name, status, detail):
        checks.append(dict(name=name, status=status, detail=detail))
        print(f'{status}: {name}', flush=True)

    def run(name, command, cwd, env, expected_error=None):
        try:
            proc = subprocess.run(command, cwd=cwd, env=env, capture_output=True,
                                  text=True, timeout=120)
            text = proc.stdout + '\nSTDERR:\n' + proc.stderr
            (output / (name + '.log')).write_text(text)
            if expected_error:
                status = ('CONFIRMED_BLOCKER' if proc.returncode != 0 and
                          expected_error in text else 'FAIL')
            else:
                status = 'PASS' if proc.returncode == 0 else 'FAIL'
            record(name, status, {'returncode': proc.returncode,
                                 'log': name + '.log',
                                 'expected_error': expected_error})
            return proc
        except subprocess.TimeoutExpired:
            record(name, 'FAIL', 'Timed out after 120 seconds')
            return None

    distributions = ['numpy', 'scipy', 'pandas', 'scikit-learn', 'matplotlib',
                     'seaborn', 'networkx', 'psutil', 'scapy']
    versions = {}
    for name in distributions:
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            versions[name] = None
    with tempfile.TemporaryDirectory(prefix='iot-ad-check-') as scratch:
        scratch = Path(scratch)
        env = os.environ.copy()
        env.update(MPLBACKEND='Agg', MPLCONFIGDIR=str(scratch / 'mpl'),
                   XDG_CACHE_HOME=str(scratch / 'cache'), PYTHONHASHSEED='0')
        # Set cache locations before importing plotting packages in this process.
        os.environ.update({k: env[k] for k in ['MPLBACKEND', 'MPLCONFIGDIR',
                                              'XDG_CACHE_HOME']})
        for mod in ['numpy', 'scipy', 'pandas', 'sklearn', 'matplotlib', 'seaborn',
                    'networkx', 'psutil', 'scapy.all', 'tkinter']:
            try:
                module = importlib.import_module(mod)
                record('import_' + mod, 'PASS', getattr(module, '__version__',
                       str(getattr(module, 'TkVersion', 'imported'))))
            except Exception as exc:
                record('import_' + mod, 'FAIL', repr(exc))
        # Check syntax without importing or executing device-control scripts.
        for path in sorted(source.glob('*.py')):
            try:
                ast.parse(path.read_text(), filename=path.name)
                record('syntax_' + path.name, 'PASS', 'AST parse only')
            except SyntaxError as exc:
                record('syntax_' + path.name, 'FAIL', str(exc))
        run('pip-check', [sys.executable, '-m', 'pip', 'check'], scratch, env)

        tshark = shutil.which(args.tshark)
        if not tshark:
            record('tshark', 'FAIL', 'Executable not found')
        else:
            tshark = str(Path(tshark).resolve())
            env['PATH'] = str(Path(tshark).parent) + os.pathsep + env.get('PATH', '')
            run('tshark-version', [tshark, '--version'], scratch, env)
            real = scratch / 'real-capture'
            real.mkdir()
            capture = source / 'Dataset' / '10action1.pcap'
            fields = ['frame.time_epoch', 'ip.src', 'ip.dst', 'frame.len',
                      'tcp.port', 'tcp.flags']
            cmd = [tshark, '-r', str(capture), '-T', 'fields', '-2']
            for field in fields:
                cmd.extend(['-e', field])
            cmd.extend(['-E', 'separator=,', '-E', 'occurrence=f'])
            proc = run('tshark-real-capture', cmd, real, env)
            if proc and proc.returncode == 0:
                count = len(proc.stdout.splitlines())
                record('real-capture-row-count', 'PASS' if count == 809 else 'FAIL', count)
                (real / '10action1.csv').write_text(proc.stdout)
            from scapy.all import PcapReader, rdpcap, wrpcap
            with PcapReader(str(capture)) as reader:
                packets = [next(reader) for _ in range(5)]
            roundtrip = real / 'roundtrip.pcap'
            wrpcap(str(roundtrip), packets)
            restored = rdpcap(str(roundtrip))
            equal = len(restored) == 5 and all(
                bytes(a) == bytes(b) and a.time == b.time
                for a, b in zip(packets, restored))
            record('scapy-real-capture-roundtrip', 'PASS' if equal else 'FAIL',
                   'Five real packets read/written; bytes and timestamps compared')
            shutil.copy2(capture, real / capture.name)
            run('upstream-preprocess-unmodified',
                [sys.executable, str(source / 'preprocess.py')], real, env,
                expected_error='FileNotFoundError')

        # Running offline scripts in an empty directory identifies missing inputs
        # without writing to or changing the upstream repository.
        empty = scratch / 'empty'
        empty.mkdir()
        for filename in ['trainandtest.py', 'validation.py',
                         'traindeviceinteraction.py', 'Rollback.py']:
            run('missing-input-' + filename[:-3],
                [sys.executable, str(source / filename)], empty, env,
                expected_error='FileNotFoundError')

        import numpy as np
        import pandas as pd
        from sklearn.ensemble import RandomForestClassifier
        import pickle
        fixtures = scratch / 'synthetic-fixtures'
        fixtures.mkdir()
        labels = np.repeat([0, 1], 40)
        df = pd.DataFrame({
            'Time': np.arange(80) / 10,
            'SourceIP': ['192.0.2.1'] * 80,
            'DestinationIP': ['192.0.2.2'] * 80,
            'DestinationPort': np.where(labels == 0, 443, 1883),
            'Length': np.where(labels == 0, 100, 800),
            'FlagValue': np.where(labels == 0, '0x0010', '0x0018'),
            'Label': labels,
        })
        df.to_csv(fixtures / 'pptp.csv', index=False)
        pd.DataFrame({'Current Temp (F)': np.where(labels == 0, 65, 85),
                      'AC': labels, 'Fan': labels, 'Label': labels}).to_csv(
                          fixtures / 'devicestate0.csv', index=False)
        feature_columns = ['DestinationPort', 'Length', 'FlagValue']
        X = df[feature_columns].copy()
        X['FlagValue'] = X['FlagValue'].map({'0x0010': 10, '0x0018': 18})
        model = RandomForestClassifier(n_estimators=10, random_state=0).fit(X, labels)
        with (fixtures / 'RandomForest_profilespingpong.pkl').open('wb') as stream:
            pickle.dump(model, stream)
        for filename in ['trainandtest.py', 'validation.py',
                         'traindeviceinteraction.py', 'Rollback.py', 'CPUusage.py']:
            run('synthetic-' + filename[:-3],
                [sys.executable, str(source / filename)], fixtures, env)
        # Use each script's real feature selection to check timestamp invariance.
        changed = df.copy()
        changed['Time'] = changed['Time'] + np.arange(len(df)) * 0.05
        for filename in ['trainandtest.py', 'validation.py', 'DeviceProfileTrain.py']:
            tree = ast.parse((source / filename).read_text())
            selections = [node.value.slice for node in ast.walk(tree)
                          if isinstance(node, ast.Assign)
                          and any(isinstance(t, ast.Name) and t.id == 'X'
                                  for t in node.targets)
                          and isinstance(node.value, ast.Subscript)
                          and isinstance(node.value.slice, ast.List)]
            columns = [item.value for item in selections[0].elts]
            same = df[columns].equals(changed[columns])
            record('timing-invariance-' + filename, 'PASS' if same else 'FAIL', columns)
        record('DeviceProfileTrain-end-to-end', 'NOT_RUN',
               'Interactive file picker and missing train.csv; syntax/imports only')
        record('DeviceStateData-live-hardware', 'NOT_RUN',
               'No network discovery, device reads, or device commands executed')
        record('complexmodel-end-to-end', 'NOT_RUN',
               'Separate neural environment probe; missing MonIoT/MonIoT.csv')
    try:
        revision = subprocess.check_output(['git', '-C', str(source),
                                            'rev-parse', 'HEAD'], text=True).strip()
    except Exception:
        revision = 'unknown'
    report = {'python': sys.version, 'platform': platform.platform(),
              'machine': platform.machine(), 'source_commit': revision,
              'versions': versions, 'checks': checks,
              'scope': 'Dependency smoke checks; synthetic scores are not research results.'}
    (output / 'core-results.json').write_text(json.dumps(report, indent=2) + '\n')
    return 1 if any(check['status'] == 'FAIL' for check in checks) else 0


if __name__ == '__main__':
    raise SystemExit(main())
