"""A dimensioned drawing, then the same page as a 300 dpi scan (image only).

usage: python make_dims.py <out_dir>   (needs reportlab, and pdftoppm from Poppler on the PATH)
"""
import sys, subprocess, os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
out = sys.argv[1]
W, H = landscape(letter)
c = canvas.Canvas(os.path.join(out, "dims-vector.pdf"), pagesize=(W, H))
c.setLineWidth(0.8)
def arrow(x, y, dx, dy):  # filled arrowhead with its tip at (x, y), pointing along (dx, dy)
    import math
    L, w = 9, 3
    n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
    bx, by = x - ux * L, y - uy * L
    p = c.beginPath(); p.moveTo(x, y); p.lineTo(bx - uy * w, by + ux * w); p.lineTo(bx + uy * w, by - ux * w); p.close()
    c.drawPath(p, fill=1, stroke=0)
def hdim(x0, x1, y, text, size=14):
    c.setFont("Helvetica", size)
    tw = c.stringWidth(text, "Helvetica", size); mid = (x0 + x1) / 2
    gap = 4
    c.line(x0, y, mid - tw / 2 - gap, y); c.line(mid + tw / 2 + gap, y, x1, y)
    arrow(x0, y, -1, 0); arrow(x1, y, 1, 0)
    c.drawCentredString(mid, y - size * 0.35, text)
    c.line(x0, y - 12, x0, y + 30); c.line(x1, y - 12, x1, y + 30)
def hdim_outside(x0, x1, y, text, size=14):  # arrows outside the extension lines, text to the right
    c.setFont("Helvetica", size)
    c.line(x0 - 30, y, x0, y); arrow(x0, y, 1, 0)
    c.line(x1, y, x1 + 30, y); arrow(x1, y, -1, 0)
    c.drawString(x1 + 6, y - size * 0.35, text)
    c.line(x0, y - 12, x0, y + 30); c.line(x1, y - 12, x1, y + 30)
def vdim(x, y0, y1, text, size=14):
    c.setFont("Helvetica", size)
    tw = c.stringWidth(text, "Helvetica", size); mid = (y0 + y1) / 2; gap = 4
    c.line(x, y0, x, mid - tw / 2 - gap); c.line(x, mid + tw / 2 + gap, x, y1)
    arrow(x, y0, 0, -1); arrow(x, y1, 0, 1)
    c.saveState(); c.translate(x + size * 0.35, mid); c.rotate(90); c.drawCentredString(0, 0, text); c.restoreState()
    c.line(x - 12, y0, x + 30, y0); c.line(x - 12, y1, x + 30, y1)
# the part: an L block
c.rect(200, 200, 160, 220)
hdim(200, 360, 160, "2.710")
vdim(150, 200, 420, "3.990")
hdim(450, 650, 470, "1.293in")
hdim(450, 600, 430, "1.063in")
hdim_outside(470, 520, 380, "0.170in")
c.rect(450, 230, 200, 150)
vdim(700, 230, 380, "1.250")
c.setFont("Helvetica", 14); c.drawString(450, 150, "MATERIAL: 1018 CRS   QTY: 4")
c.save()
subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", "-singlefile", os.path.join(out, "dims-vector.pdf"), os.path.join(out, "dims")], check=True)
c = canvas.Canvas(os.path.join(out, "dims-scan.pdf"), pagesize=(W, H))
c.drawImage(os.path.join(out, "dims.png"), 0, 0, W, H)
c.save()
print("ok")
