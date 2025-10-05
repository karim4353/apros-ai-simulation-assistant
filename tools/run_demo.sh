#!/usr/bin/env bash
set -e
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r environment/requirements.txt
python tools/seed_synthetic_data.py --out surrogate/data/train.csv --n 300
python -m apros_ai.surrogate.train --config surrogate/configs/example.yaml
python -m apros_ai.optimizer.bayes_opt_wrapper
echo 'Results in experiments/results/'
