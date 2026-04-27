from reportlab.pdfgen import canvas
import textwrap
import pathlib

input_md = pathlib.Path('JupyterLab_Lab_Instructions.md')
output_pdf = pathlib.Path('JupyterLab_Lab_Instructions.pdf')

text = input_md.read_text(encoding='utf-8')

c = canvas.Canvas(str(output_pdf), pagesize=(595.27, 841.89))  # A4 portrait
x = 40
y = 820
line_height = 14

for line in text.splitlines():
    for wrap in textwrap.wrap(line, width=85):
        if y < 40:
            c.showPage()
            y = 820
        c.drawString(x, y, wrap)
        y -= line_height

c.save()
print(f"PDF saved to {output_pdf}")
