def test_opt_stub():
    from apros_ai.optimizer.bayes_opt_wrapper import run_optimization
    res = run_optimization({'n_calls':5})
    assert 'x' in res and 'fun' in res
