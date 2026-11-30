"""Values that start with a narrow glyph (a 1, a minus sign), drawn alone, then the page as a
300 dpi scan (image only).

usage: python make_lead.py <out_dir>   (needs reportlab, and pdftoppm from Poppler on the PATH)
Columns: Helvetica 10, 12, 14, 18 pt, then Courier 10 and 12 pt.
"""
import sys, subprocess, os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, letter
out = sys.argv[1]
W, H = landscape(letter)
VALUES = ["1.250", "1.293in", "1.125", "1.750", "1,092.00", "1500", "-1,250.00", "-45.10", "-0.005", "0.250"]
COLS = [("Helvetica", 10), ("Helvetica", 12), ("Helvetica", 14), ("Helvetica", 18), ("Courier", 10), ("Courier", 12)]
c = canvas.Canvas(os.path.join(out, "lead-vector.pdf"), pagesize=(W, H))
for i, v in enumerate(VALUES):
    for j, (font, size) in enumerate(COLS):
        c.setFont(font, size)
        c.drawString(40 + 125 * j, H - 60 - 52 * i, v)
c.save()
subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", "-singlefile", os.path.join(out, "lead-vector.pdf"), os.path.join(out, "lead")], check=True)
c = canvas.Canvas(os.path.join(out, "lead-scan.pdf"), pagesize=(W, H))
c.drawImage(os.path.join(out, "lead.png"), 0, 0, W, H)
c.save()
print("ok")
