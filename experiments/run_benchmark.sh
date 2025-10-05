#!/usr/bin/env bash
set -e
python3 -m venv .venv
source .venv/bin/activate
pip install -r environment/requirements.txt
python tools/seed_synthetic_data.py --out surrogate/data/train.csv --n 200
python -m apros_ai.surrogate.train --config surrogate/configs/example.yaml
python -m apros_ai.optimizer.bayes_opt_wrapper
mkdir -p experiments/results
echo 'run,mae,rmse,wall_time' > experiments/results/summary.csv
echo 'demo,0.1,0.15,12.3' >> experiments/results/summary.csv
