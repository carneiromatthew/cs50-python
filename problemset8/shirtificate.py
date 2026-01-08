from fpdf import FPDF


class PDF(FPDF):
    def header(self):
        # Title
        self.set_font("helvetica", "B", 40)
        self.cell(0, 30, "CS50 Shirtificate", align="C")
        self.ln(10)

        # Shirt image (centered-ish on page)
        # x=10, y=55, w=190 fits nicely on A4 portrait
        self.image("shirtificate.png", x=10, y=55, w=190)


def main():
    name = input("Name: ").strip()

    pdf = PDF()
    pdf.add_page()

    # Text on the shirt
    pdf.set_font("helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)

    # Place text roughly across the chest area, centered
    pdf.set_xy(0, 130)
    pdf.cell(0, 10, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
