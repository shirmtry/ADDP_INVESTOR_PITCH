import sys
sys.stdout.reconfigure(encoding="utf-8")
import docx

path = r"C:\Users\dinht\Desktop\ADDP_INVESTOR_PITCH\ADDP_PRESENTER_NOTES_VI.docx"
d = docx.Document(path)
old = "phí chuyến 57%, triển khai 21%, nền tảng 22%"
new = "phí nền tảng 57%, phí chuyến 22%, triển khai 21%"
changed = 0
for p in d.paragraphs:
    if old in p.text:
        print("found para", len(p.runs), "runs")
        for r in p.runs:
            if old in r.text:
                r.text = r.text.replace(old, new)
                changed += 1
        # fallback if split across runs
        if changed == 0:
            full = p.text.replace(old, new)
            for r in p.runs:
                r.text = ""
            if p.runs:
                p.runs[0].text = full
            else:
                p.add_run(full)
            changed += 1
d.save(path)
print("changed", changed)
