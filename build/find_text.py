import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation

p = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx"
prs = Presentation(p)
needle = "tự động theo 30 giây"
for i, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        if needle in sh.text_frame.text:
            print("slide", i, "shape", sh.shape_id, repr(sh.text_frame.text))
            for pi, para in enumerate(sh.text_frame.paragraphs):
                print(" para", pi, "runs", len(para.runs))
                for ri, r in enumerate(para.runs):
                    print("   run", ri, repr(r.text))
