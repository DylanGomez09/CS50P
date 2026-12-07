from bank import value

def test_hello():
    assert value("hello") == 0
    assert value("Hello, Newman") == 0
    assert value("  HELLO  ") == 0

def test_starts_with_h():
    assert value("hey") == 20
    assert value("How are you doing?") == 20
    assert value("Hi") == 20

def test_other():
    assert value("What's happening?") == 100
    assert value("Good morning") == 100
