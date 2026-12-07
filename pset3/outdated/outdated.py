def main():
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    while True:
        date_str = input("Date: ").strip()

        # Formato numérico: M/D/YYYY
        if "/" in date_str:
            try:
                m, d, y = date_str.split("/")
                m, d, y = int(m), int(d), int(y)
                if 1 <= m <= 12 and 1 <= d <= 31:
                    print(f"{y:04d}-{m:02d}-{d:02d}")
                    break
            except ValueError:
                pass

        # Formato texto: Month D, YYYY
        elif "," in date_str:
            try:
                parts = date_str.split(",")
                month_day = parts[0].strip().split(" ")
                y = int(parts[1].strip())
                m_str = month_day[0]
                d = int(month_day[1])

                if m_str in months:
                    m = months.index(m_str) + 1
                    if 1 <= d <= 31:
                        print(f"{y:04d}-{m:02d}-{d:02d}")
                        break
            except (ValueError, IndexError):
                pass

if __name__ == "__main__":
    main()
