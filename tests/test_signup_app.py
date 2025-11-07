def is_strong_password(pwd: str) -> bool:
    return len(pwd) >= 8 and any(c.isdigit() for c in pwd)

def test_password_strength_ok():
    assert is_strong_password("Abcd1234")

def test_password_strength_weak():
    assert not is_strong_password("abc")
