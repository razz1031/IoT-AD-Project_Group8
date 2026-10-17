#!/usr/bin/env python3
"""Probe original Keras imports and a tiny CPU-only synthetic fit, not paper results."""
import argparse
import ast
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import sys
import traceback

os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '2')
os.environ.setdefault('TF_NUM_INTRAOP_THREADS', '1')
os.environ.setdefault('TF_NUM_INTEROP_THREADS', '1')

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
checks = []
versions = {name: importlib.metadata.version(name) for name in
            ['tensorflow-macos', 'keras', 'numpy', 'scikit-learn', 'jax', 'jaxlib']}
namespace = {}
tree = ast.parse((args.source / 'complexmodel.py').read_text())
seen = set()
for node in tree.body:
    if not isinstance(node, (ast.Import, ast.ImportFrom)):
        continue
    statement = ast.unparse(node)
    if 'keras' not in statement and 'tensorflow' not in statement:
        continue
    if statement in seen:
        continue
    seen.add(statement)
    try:
        exec(compile(ast.Module(body=[node], type_ignores=[]), '<import-probe>', 'exec'),
             namespace)
        checks.append({'name': statement, 'status': 'PASS'})
    except Exception as exc:
        checks.append({'name': statement, 'status': 'FAIL', 'error': repr(exc)})
    print(checks[-1], flush=True)

try:
    import numpy as np
    import tensorflow as tf
    from keras.models import Sequential
    from keras.layers import Dense
    from keras.wrappers.scikit_learn import KerasClassifier
    tf.keras.utils.set_random_seed(0)
    def build_model():
        model = Sequential([Dense(4, activation='relu', input_shape=(3,)),
                            Dense(1, activation='sigmoid')])
        model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        return model
    X = np.array([[0, 0, 0], [1, 1, 1]] * 8, dtype=np.float32)
    y = np.array([0, 1] * 8)
    wrapper = KerasClassifier(build_fn=build_model, epochs=1, batch_size=4, verbose=0)
    wrapper.fit(X, y)
    pred = wrapper.predict(X)
    assert len(pred) == len(y)
    checks.append({'name': 'legacy-wrapper-synthetic-fit-predict', 'status': 'PASS',
                   'detail': '16 synthetic rows, 1 epoch; no accuracy claim'})
except Exception as exc:
    checks.append({'name': 'legacy-wrapper-synthetic-fit-predict', 'status': 'FAIL',
                   'error': repr(exc), 'traceback': traceback.format_exc()})
print(checks[-1], flush=True)
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps({'python': sys.version, 'platform': platform.platform(),
                                  'versions': versions, 'checks': checks}, indent=2) + '\n')
raise SystemExit(1 if any(c['status'] == 'FAIL' for c in checks) else 0)
