import numpy as np
from skopt import gp_minimize
from skopt.space import Real
from surrogate.sim import simulate

def _objective(x):
    params = {'gain': float(x[0]), 'tau': float(x[1]), 'freq': float(x[2]), 'damping': float(x[3])}
    df = simulate(params, t_max=50)
    return float(df['y'].mean())

def run_optimization(config):
    n_calls = int(config.get('n_calls', 30))
    space = [Real(0.5, 2.0, name='gain'), Real(5.0,30.0,name='tau'), Real(0.05,0.5,name='freq'), Real(0.01,0.2,name='damping')]
    res = gp_minimize(_objective, space, n_calls=n_calls, random_state=0)
    return {'x': res.x, 'fun': float(res.fun)}

if __name__ == '__main__':
    print(run_optimization({'n_calls':10}))
