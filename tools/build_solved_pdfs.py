#!/usr/bin/env python3
"""Rebuild OpenAI_Solved_PS.pdf / OpenAI_Solved_PE.pdf = new contents page + the original PDF (tools/base-*.pdf, minus its
old contents page) + every question listed in tools/solved-*-additions.list.
To add a question: append "file.md | Title (date)" to the right additions list, then run: python3 tools/build_solved_pdfs.py
"""
import os, re, subprocess, tempfile, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
LIST = re.compile(r"^\s*(?:[-*]|\d+\.)\s")
def fix(text):
    out, prev = [], ""
    for line in text.split("\n"):
        t, l = line.lstrip().startswith("|"), bool(LIST.match(line))
        pt, pl = prev.lstrip().startswith("|"), bool(LIST.match(prev)) or (prev.startswith("   ") and prev.strip())
        if prev.strip() and ((t and not pt) or (l and not pl)): out.append("")
        out.append(line); prev = line
    return "\n".join(out)
def pdf_from_md(parts, out, toc_title=None):
    tmp = tempfile.mkdtemp(); md, html = os.path.join(tmp, "a.md"), os.path.join(tmp, "a.html")
    open(md, "w", encoding="utf-8").write("\n\n".join(parts))
    args = ["pandoc", md, "-f", "markdown", "-t", "html5", "-s", "--metadata", "lang=en",
            "--metadata", f"pagetitle={toc_title or 'x'}", "-c", os.path.join(ROOT, "tools/solved.css"), "-o", html]
    subprocess.run(args, check=True, stderr=subprocess.DEVNULL)
    subprocess.run(["node", "tools/render_pdf.js", html, out], check=True)
def build(kind, title):
    base, adds = f"tools/base-{kind}.pdf", f"tools/solved-{kind}-additions.list"
    titles = [t.strip() for t in open(f"tools/base-{kind}.titles", encoding="utf-8") if t.strip()]
    rows = [r.strip() for r in open(adds, encoding="utf-8") if r.strip() and not r.startswith("#")] if os.path.exists(adds) else []
    tmp = tempfile.mkdtemp(); pieces = []
    # new contents page
    toc = "<h1 class='doc-title'>" + H.escape(title) + "</h1>\n<ul style='list-style:none;padding:0'>" + "".join(
        f"<li style='margin:6px 0;font-weight:600;font-size:11pt'>{H.escape(t)}</li>" for t in titles + [r.split('|',1)[1].strip() for r in rows]) + "</ul>"
    pdf_from_md([toc], os.path.join(tmp, "toc.pdf"), title); pieces.append(os.path.join(tmp, "toc.pdf"))
    # original pages, minus old contents page
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", base], capture_output=True, text=True).stdout).group(1))
    subprocess.run(["pdfseparate", "-f", "2", "-l", str(n), base, os.path.join(tmp, "b-%03d.pdf")], check=True)
    pieces += sorted(os.path.join(tmp, f) for f in os.listdir(tmp) if f.startswith("b-"))
    if rows:
        parts = []
        for r in rows:
            f, t = [x.strip() for x in r.split("|", 1)]
            body = re.sub(r"^(#{1,5}) ", lambda m: "#" + m.group(1) + " ", fix(open(f, encoding="utf-8").read()), flags=re.M)
            parts.append(f'<div class="q">\n\n# {t}\n\n{body}\n\n</div>')
        pdf_from_md(parts, os.path.join(tmp, "adds.pdf"), title); pieces.append(os.path.join(tmp, "adds.pdf"))
    out = f"OpenAI_Solved_{kind.upper()}.pdf"
    subprocess.run(["pdfunite", *pieces, out], check=True)
    pages = re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", out], capture_output=True, text=True).stdout).group(1)
    print(f"built {out} ({pages} pages, {len(titles)+len(rows)} questions)")
build("ps", "OpenAI: Solved Product Sense")
build("pe", "OpenAI: Solved Product Execution")
