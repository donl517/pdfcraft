"""Dimension values with arrowheads close to them, then the page as a 300 dpi scan (image only).

usage: python make_arrows.py <out_dir>   (needs reportlab, and pdftoppm from Poppler on the PATH)
Each row: an arrowhead pointing at the value from the left or right, its tip a given gap from the
value's ink, with a short leader line behind it, as CAD draws a dimension too narrow for its text.
"""
import sys, subprocess, os, math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
out = sys.argv[1]
W, H = landscape(letter)
c = canvas.Canvas(os.path.join(out, "arrows-vector.pdf"), pagesize=(W, H))
c.setLineWidth(0.8)
SIZE = 14
def arrow(x, y, dx):  # filled arrowhead, tip at (x, y), pointing along dx (+1 right, -1 left)
    L, w = 9, 3
    p = c.beginPath(); p.moveTo(x, y); p.lineTo(x - dx * L, y + w); p.lineTo(x - dx * L, y - w); p.close()
    c.drawPath(p, fill=1, stroke=0)
values = ["0.170in", "2.710", "1.125", "0.060in", "3.990", "1.250"]
gaps = [1, 2, 4, 8]
y = H - 60
c.setFont("Helvetica", 10); c.drawString(40, y + 20, "gap (pt):  " + "   ".join(str(g) for g in gaps))
for row, v in enumerate(values):
    y = H - 90 - row * 70
    for col, gap in enumerate(gaps):
        x0 = 60 + col * 180
        tw = c.stringWidth(v, "Helvetica", SIZE)
        mid = y + SIZE * 0.35  # the digits' middle height
        if row % 2 == 0:
            # arrow from the left pointing right at the value
            tip = x0 + 30
            c.line(tip - 30, mid, tip - 9, mid); arrow(tip, mid, +1)
            c.setFont("Helvetica", SIZE); c.drawString(tip + gap, y, v)
        else:
            # value, then an arrow from the right pointing left at it
            c.setFont("Helvetica", SIZE); c.drawString(x0, y, v)
            tip = x0 + tw + gap
            arrow(tip, mid, -1); c.line(tip + 9, mid, tip + 30, mid)
c.save()
subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", "-singlefile", os.path.join(out, "arrows-vector.pdf"), os.path.join(out, "arrows")], check=True)
c = canvas.Canvas(os.path.join(out, "arrows-scan.pdf"), pagesize=(W, H))
c.drawImage(os.path.join(out, "arrows.png"), 0, 0, W, H)
c.save()
print("ok")
