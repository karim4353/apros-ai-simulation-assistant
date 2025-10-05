#!/usr/bin/env bash
jupyter nbconvert --to notebook --execute notebooks/00_quick_demo.ipynb --ExecutePreprocessor.timeout=600 --output out/notebooks/00_quick_demo_executed.ipynb
