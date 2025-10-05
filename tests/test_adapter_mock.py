def test_adapter_mock():
    from apros_ai.apros_adapter import confirm
    assert callable(confirm)
