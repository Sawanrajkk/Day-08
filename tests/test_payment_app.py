class InsufficientFunds(Exception):
    pass

def charge(balance: float, amount: float) -> float:
    if amount > balance:
        raise InsufficientFunds("Not enough balance")
    return balance - amount

def test_charge_success():
    assert charge(100.0, 40.0) == 60.0

def test_charge_insufficient():
    import pytest
    with pytest.raises(InsufficientFunds):
        charge(10.0, 25.0)
