# Evaluation Plan

Metrics:
- RMSE, MAE, R2 between surrogate and full simulator outputs.
- Inference speed (ms per case), wall-clock time for batch evaluations.
- Number of full (costly) simulation runs avoided when using surrogate in optimization loops.

Experiment matrix:
- Vary dataset size: small (100), medium (500), large (2000)
- Vary noise levels: low, medium, high
- Seeds: at least 5 distinct seeds per configuration

Sample sizes are intentionally small for quick demos; scale up for thesis experiments.
