"""Values that start with a 1, alone on a page in Helvetica 10, 12, 14 and 18 pt, then the page as a
300 dpi scan (image only).

usage: python make_plain.py   (writes into the current folder; needs reportlab, and pdftoppm from
Poppler on the PATH)
"""
import sys, subprocess, os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, letter
W, H = landscape(letter)
c = canvas.Canvas("plain-vector.pdf", pagesize=(W, H))
vals = ["1.250", "1.293in", "1.125", "1.063", "1.250in", "12.50", "0.250", "1.750"]
for i, v in enumerate(vals):
    for j, x in enumerate([60, 260, 460, 660]):
        c.setFont("Helvetica", [10, 12, 14, 18][j]); c.drawString(x, H - 80 - 60 * i, v)
c.save()
subprocess.run(["pdftoppm", "-r", "300", "-gray", "-png", "-singlefile", "plain-vector.pdf", "plain"], check=True)
c = canvas.Canvas("plain-scan.pdf", pagesize=(W, H)); c.drawImage("plain.png", 0, 0, W, H); c.save()
