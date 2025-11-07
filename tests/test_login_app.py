def login(username, password):
    return username == "standard_user" and password == "secret_sauce"

def test_valid_login():
    assert login("standard_user", "secret_sauce") is True

def test_invalid_login():
    assert login("wrong_user", "secret_sauce") is False
