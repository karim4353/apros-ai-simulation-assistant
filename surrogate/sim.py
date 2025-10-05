"""Synthetic Apros-like simulator for fallback and development.
Generates time-series data given a set of input parameters.
"""
import numpy as np
import pandas as pd
import os

def simulate(params, t_max=100, dt=1.0, noise=0.01):
    t = np.arange(0, t_max, dt)
    gain = params.get('gain', 1.0)
    tau = params.get('tau', 10.0)
    freq = params.get('freq', 0.1)
    damping = params.get('damping', 0.05)
    y_step = gain * (1 - np.exp(-t / (tau + 1e-6)))
    y_osc = (1.0 / (1.0 + damping * t)) * np.sin(2*np.pi*freq*t)
    y = y_step + 0.2 * y_osc
    y = y + noise * np.random.randn(len(t))
    df = pd.DataFrame({'t': t, 'y': y})
    return df

def generate_case_csv(out_path, params, t_max=100, dt=1.0):
    df = simulate(params, t_max=t_max, dt=dt)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df.to_csv(out_path, index=False)
    return out_path

def generate_dataset(out_csv, n=200, t_max=50):
    import os
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    rows = []
    for i in range(n):
        p = {
            'gain': float(np.random.uniform(0.5, 2.0)),
            'tau': float(np.random.uniform(5.0, 30.0)),
            'freq': float(np.random.uniform(0.05, 0.5)),
            'damping': float(np.random.uniform(0.01, 0.2))
        }
        df = simulate(p, t_max=t_max)
        row = {f'y_{j}': float(v) for j,v in enumerate(df['y'].values)}
        row.update(p)
        rows.append(row)
    import pandas as pd
    pd.DataFrame(rows).to_csv(out_csv, index=False)
    return out_csv
