import urllib.request
import os
from fpdf import FPDF


class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 48)
        self.cell(0, 50, "CS50 Shirtificate", align="C")
        self.ln(20)


def main():
    name = input("Name: ")

    # Descargamos shirtificate.png si no existe
    if not os.path.exists("shirtificate.png"):
        urllib.request.urlretrieve(
            "https://cs50.harvard.edu/python/2022/psets/8/shirtificate/shirtificate.png",
            "shirtificate.png"
        )

    pdf = PDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_auto_page_break(auto=False, margin=0)

    # Centramos la imagen de la remera
    # A4 tiene 210mm de ancho. 190mm de ancho deja 10mm de margen a cada lado.
    pdf.image("shirtificate.png", x=10, y=70, w=190)

    # Texto blanco encima de la remera
    pdf.set_font("Helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(0, 140)
    pdf.cell(210, 10, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
