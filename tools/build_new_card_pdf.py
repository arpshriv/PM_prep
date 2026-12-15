#!/usr/bin/env python3
"""Build OpenAI_Solved_PS_New_Card.pdf: only the solved PS answers that follow the rebuilt PS index card
(listed in tools/solved-ps-newcard.list, "file.md | Title (date)"). Run: python3 tools/build_new_card_pdf.py"""
import os, re, subprocess, tempfile, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
src = open("tools/build_solved_pdfs.py", encoding="utf-8").read().split('build("ps"')[0]
exec(src)
rows = [r.strip() for r in open("tools/solved-ps-newcard.list", encoding="utf-8") if r.strip() and not r.startswith("#")]
title = "OpenAI: Solved Product Sense (new index card)"
toc = "<h1 class='doc-title'>" + H.escape(title) + "</h1>\n<p>Answers that follow the rebuilt PS card: Clarify → five problem lines → Why OpenAI + mission → 2×2 → pains → S1/S2/S3 → Close.</p><ul style='list-style:none;padding:0'>" + "".join(
    f"<li style='margin:6px 0;font-weight:600;font-size:11pt'><a href='#q{i}' style='color:#1a4f8b;text-decoration:none'>{H.escape(r.split('|',1)[1].strip())}</a></li>" for i, r in enumerate(rows)) + "</ul>"
parts = [toc]
for i, r in enumerate(rows):
    f, t = [x.strip() for x in r.split("|", 1)]
    body = re.sub(r"^(#{1,5}) ", lambda m: "#" + m.group(1) + " ", fix(open(f, encoding="utf-8").read()), flags=re.M)
    parts.append(f'<div class="q" id="q{i}">\n\n# {t}\n\n{body}\n\n</div>')
out = "OpenAI_Solved_PS_New_Card.pdf"
pdf_from_md(parts, out, title)
print(out, re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", out], capture_output=True, text=True).stdout).group(1), "pages,", len(rows), "questions")
