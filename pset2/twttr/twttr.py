def main():
    text = input("Input: ")
    vowels = "aeiouAEIOU"
    result = "".join([c for c in text if c not in vowels])
    print(f"Output: {result}")

if __name__ == "__main__":
    main()
