import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation
import fitz

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx"
prs = Presentation(p)
print("slides", len(prs.slides), "size", prs.slide_width, prs.slide_height)
for i, s in enumerate(prs.slides, 1):
    texts = []
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            texts.append(sh.text_frame.text.strip().replace("\n", " | ")[:140])
    print(i, " || ".join(texts[:3]))

print("\nPDF")
pdf = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pdf"
d = fitz.open(pdf)
print("pages", d.page_count)
for i in range(min(d.page_count, 4)):
    print("---", i + 1, "---")
    print(d[i].get_text()[:500])
