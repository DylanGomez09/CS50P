import re
import sys

def main():
    print(convert(input("Hours: ")))

def convert(s):
    pattern = r"^([1-9]|1[0-2])(?::([0-5][0-9]))?\s+(AM|PM)\s+to\s+([1-9]|1[0-2])(?::([0-5][0-9]))?\s+(AM|PM)$"
    match = re.search(pattern, s.strip())
    if not match:
        raise ValueError

    h1, m1, meridiem1, h2, m2, meridiem2 = match.groups()
    m1 = m1 if m1 else "00"
    m2 = m2 if m2 else "00"

    return f"{to_24(h1, m1, meridiem1)} to {to_24(h2, m2, meridiem2)}"

def to_24(hour, minute, meridiem):
    h = int(hour)
    if meridiem == "AM":
        h = 0 if h == 12 else h
    elif meridiem == "PM":
        h = 12 if h == 12 else h + 12
    return f"{h:02}:{minute}"

if __name__ == "__main__":
    main()
