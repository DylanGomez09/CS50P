from datetime import date
import sys
import inflect

p = inflect.engine()


def main():
    dob_input = input("Date of Birth: ")
    try:
        minutes = get_minutes(dob_input, date.today())
        print(minutes_to_words(minutes))
    except ValueError:
        sys.exit("Invalid date")


def get_minutes(dob_str, today_date):
    dob = date.fromisoformat(dob_str)
    delta = today_date - dob
    return delta.days * 24 * 60


def minutes_to_words(minutes):
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
