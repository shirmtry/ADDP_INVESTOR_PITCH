import sys
sys.stdout.reconfigure(encoding="utf-8")
import re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

SRC = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_VI.pptx"
DST = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_INVESTOR_PITCH_SHORT_VI.pptx"

KEEP = [0, 1, 2, 4, 5, 7, 8, 13, 17, 18]  # 1,2,3,5,6,8,9,14,18,19

prs = Presentation(SRC)
sldIdLst = prs.slides._sldIdLst
slides = list(sldIdLst)

remove = [i for i in range(len(slides)) if i not in KEEP]
for i in sorted(remove, reverse=True):
    rId = slides[i].get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
    prs.part.drop_rel(rId)
    sldIdLst.remove(slides[i])

# Renumber page footers and append a short-version label on cover.
for new_idx, slide in enumerate(prs.slides):
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        txt = sh.text_frame.text
        if re.match(r"^\d{1,2}\s*/\s*28$", txt.strip()):
            new_txt = f"{new_idx + 1:02d} / 10" if new_idx > 0 else txt
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    r.text = ""
                if p.runs:
                    p.runs[0].text = new_txt
                else:
                    p.add_run().text = new_txt

# Add short-version label to cover.
cover = prs.slides[0]
label = cover.shapes.add_textbox(Inches(0.62), Inches(6.78), Inches(5.5), Inches(0.3))
tf = label.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
r = p.add_run()
r.text = "BẢN RÚT GỌN 10 PHÚT · DÙNG CHO MEETING NHANH"
r.font.name = "Segoe UI"
r.font.size = Pt(9)
r.font.bold = True
r.font.color.rgb = RGBColor(0xC9, 0xA2, 0x27)

prs.save(DST)
print("saved", DST, "slides", len(prs.slides))
for i, s in enumerate(prs.slides, 1):
    title = ""
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            title = sh.text_frame.text.strip().split("\n")[0][:80]
            break
    print(i, title)
