import sys
import os
from PIL import Image, ImageOps

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    valid_extensions = [".jpg", ".jpeg", ".png"]
    ext_in = os.path.splitext(input_path)[1].lower()
    ext_out = os.path.splitext(output_path)[1].lower()

    if ext_in not in valid_extensions or ext_out not in valid_extensions:
        sys.exit("Invalid output")

    if ext_in != ext_out:
        sys.exit("Input and output have different extensions")

    try:
        shirt = Image.open("shirt.png")
    except FileNotFoundError:
        # Descargamos shirt.png si no existe en el directorio local
        import urllib.request
        urllib.request.urlretrieve("https://cs50.harvard.edu/python/2022/psets/6/shirt/shirt.png", "shirt.png")
        shirt = Image.open("shirt.png")

    try:
        photo = Image.open(input_path)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    size = shirt.size
    photo_fitted = ImageOps.fit(photo, size)
    photo_fitted.paste(shirt, shirt)
    photo_fitted.save(output_path)

if __name__ == "__main__":
    main()
