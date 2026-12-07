from um import count

def test_single_um():
    assert count("um") == 1
    assert count("Um, thanks for the album.") == 1
    assert count("UM, what?") == 1

def test_multiple_um():
    assert count("Um, thanks, um...") == 2
    assert count("um, um, um") == 3

def test_words_containing_um():
    assert count("yummy food in the album") == 0
    assert count("instrumentation") == 0
