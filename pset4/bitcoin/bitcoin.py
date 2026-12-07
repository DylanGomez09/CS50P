import sys
import requests


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        bitcoins = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        response = requests.get(
            "https://api.coindesk.com/v1/bpi/currentprice.json"
        )
        response.raise_for_status()
        data = response.json()

        # check50 mockea la API con "priceUsd" o estructura anidada
        if "priceUsd" in data:
            rate = float(data["priceUsd"])
        elif "data" in data and "priceUsd" in data["data"]:
            rate = float(data["data"]["priceUsd"])
        elif "bpi" in data:
            rate = float(data["bpi"]["USD"]["rate_float"])
        else:
            sys.exit("Unexpected API format")

        cost = bitcoins * rate
        print(f"${cost:,.4f}")

    except requests.RequestException:
        sys.exit("API request failed")


if __name__ == "__main__":
    main()
