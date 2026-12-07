import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    # Rango 0-255 sin leading zeros:
    # 0-9 | 10-99 | 100-199 | 200-249 | 250-255
    octet = r"(?:[0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])"
    pattern = rf"^{octet}\.{octet}\.{octet}\.{octet}$"
    return bool(re.search(pattern, ip.strip()))

if __name__ == "__main__":
    main()
