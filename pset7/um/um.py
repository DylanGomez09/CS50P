import re
import sys

def main():
    print(count(input("Text: ")))

def count(s):
    # \b asegura límite de palabra para no matchear yummy, album, etc.
    return len(re.findall(r"\bum\b", s, re.IGNORECASE))

if __name__ == "__main__":
    main()
