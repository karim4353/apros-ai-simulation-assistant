# Methods

## Surrogate Modeling
- Small MLP (PyTorch) mapping input parameters -> time-series responses.
- Training with MSE loss; evaluation with MAE, RMSE, R2.

## Parameter Optimization
- Bayesian Optimization using scikit-optimize (skopt) as primary.
- Optional: Optuna or RL-based tuner stub for future work.

## Anomaly Detection
- Autoencoder (PyTorch) and IsolationForest (scikit-learn) prototypes to flag abnormal simulation trajectories.
