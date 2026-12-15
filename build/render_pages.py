import sys
sys.stdout.reconfigure(encoding="utf-8")
import pymupdf
import os

pdf = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pdf"
out = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\render"
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(pdf)
for i in [0, 1, 2, 4, 5, 7, 8, 9, 13, 17, 18, 19, 20, 22]:
    page = doc[i]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
    path = os.path.join(out, f"slide_{i+1:02d}.png")
    pix.save(path)
    print(path, pix.width, pix.height)
