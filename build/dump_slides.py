import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx"
prs = Presentation(p)
for i in [2, 4, 8, 9, 11, 14, 15, 18, 19, 20]:
    s = prs.slides[i - 1]
    print("\n" + "=" * 30, "SLIDE", i, "=" * 30)
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            print("-", sh.text_frame.text.strip().replace("\n", " | "))
