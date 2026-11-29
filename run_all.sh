#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
python3 download_dataset.py
python3 verify_dataset.py
python3 preprocess_dataset.py
python3 -m training.train_fusion_generalized
python3 -m evaluation.evaluate_model
echo "Completed. Review results/final_test_metrics.csv."
