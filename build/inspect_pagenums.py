import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx"
prs = Presentation(p)
for i, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        txt = sh.text_frame.text
        if "/ 28" in txt or "/28" in txt:
            print(i, repr(txt))
