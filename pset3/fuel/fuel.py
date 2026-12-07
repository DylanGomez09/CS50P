def main():
    while True:
        fraction = input("Fraction: ")
        try:
            x, y = fraction.split("/")
            x = int(x)
            y = int(y)
            if y == 0:
                continue
            if x < 0 or x > y:
                continue
            percentage = round((x / y) * 100)
            break
        except (ValueError, ZeroDivisionError):
            pass

    if percentage <= 1:
        print("E")
    elif percentage >= 99:
        print("F")
    else:
        print(f"{percentage}%")


if __name__ == "__main__":
    main()
