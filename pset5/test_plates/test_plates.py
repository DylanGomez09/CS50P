from plates import is_valid

def test_length():
    assert is_valid("H") is False
    assert is_valid("OUTATIME") is False
    assert is_valid("CS50") is True

def test_beginning_alphabetical():
    assert is_valid("AA") is True
    assert is_valid("A2") is False
    assert is_valid("2A") is False
    assert is_valid("22") is False

def test_numbers_placement():
    assert is_valid("AAA222") is True
    assert is_valid("AAA22A") is False
    assert is_valid("CS05") is False

def test_punctuation():
    assert is_valid("PI3.14") is False
    assert is_valid("CS 50") is False
    assert is_valid("HELLO!") is False
