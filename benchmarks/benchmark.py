#!/usr/bin/env python3
"""Time ONNX model inference on the T3 Gemstone O1 (TI AM67A).

Runs a model from /opt/model_zoo either on the C7x accelerator (TIDL) or on
the Cortex-A53 CPU only, with random input data, and prints the average
latency and throughput. Measures inference only: no camera, pre-processing
or post-processing.

Usage (as root, after `source /opt/t3-edgeai-env`):
    python3 benchmark.py /opt/model_zoo/ONR-OD-8200-yolox-nano-lite-mmdet-coco-416x416
    python3 benchmark.py /opt/model_zoo/ONR-OD-8220-yolox-s-lite-mmdet-coco-640x640 cpu
"""
import glob
import os
import sys
import time

import numpy as np
import onnxruntime as ort

d = sys.argv[1].rstrip("/")
cpu = len(sys.argv) > 2 and sys.argv[2] == "cpu"
model = glob.glob(os.path.join(d, "model", "*.onnx"))[0]

if cpu:
    sess = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
else:
    sess = ort.InferenceSession(
        model,
        providers=["TIDLExecutionProvider", "CPUExecutionProvider"],
        provider_options=[{"artifacts_folder": os.path.join(d, "artifacts")}, {}],
    )

inp = sess.get_inputs()[0]
shape = [s if isinstance(s, int) else 1 for s in inp.shape]
dtype = {"tensor(uint8)": np.uint8, "tensor(int8)": np.int8}.get(inp.type, np.float32)
x = np.random.randint(0, 255, size=shape).astype(dtype)

for _ in range(3):  # warm-up
    sess.run(None, {inp.name: x})

n = 5 if cpu else 50
t = time.time()
for _ in range(n):
    sess.run(None, {inp.name: x})
dt = (time.time() - t) / n

print(f"{os.path.basename(d)} [{'CPU' if cpu else 'ACCELERATOR'}]: "
      f"{dt * 1000:.1f} ms -> {1 / dt:.1f} FPS")
