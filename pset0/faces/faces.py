def convert(texto):
    return texto.replace(":)", "🙂").replace(":(", "🙁")

def main():
    frase = input()
    print(convert(frase))

main()
