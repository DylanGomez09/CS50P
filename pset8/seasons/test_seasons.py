from datetime import date
import pytest
from seasons import get_minutes, minutes_to_words


def test_get_minutes():
    # Exactamente 365 días = 525600 minutos
    today = date(2000, 1, 1)
    dob = "1999-01-01"
    assert get_minutes(dob, today) == 525600

    # 2 años regulares (730 días) = 1051200 minutos
    dob_two = "1998-01-01"
    assert get_minutes(dob_two, today) == 1051200


def test_invalid_date():
    today = date(2000, 1, 1)
    with pytest.raises(ValueError):
        get_minutes("invalid-date", today)
    with pytest.raises(ValueError):
        get_minutes("1999-13-01", today)


def test_minutes_to_words():
    assert minutes_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert minutes_to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"
