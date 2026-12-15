import sys
sys.stdout.reconfigure(encoding="utf-8")
from pptx import Presentation

for path in [r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx", r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_SHORT_VI.pptx"]:
    prs = Presentation(path)
    print("\n", path)
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            if not sh.has_text_frame:
                continue
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size and r.font.size.pt < 8:
                        print(i, sh.shape_id, r.font.size.pt, repr(r.text[:120]))
