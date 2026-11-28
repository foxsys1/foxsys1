#!/usr/bin/env python3
"""Render README.md to a GitHub-ish HTML preview (light + dark panes).

Deliberately small: handles the subset of GFM this README uses — headings,
paragraphs, pipe tables, inline code, links, bold, and raw HTML blocks.
"""
import html
import re
import sys
from pathlib import Path

INLINE_CODE = re.compile(r"`([^`]+)`")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
BOLD = re.compile(r"\*\*([^*]+)\*\*")


def inline(text: str) -> str:
    out = html.escape(text, quote=False)
    out = INLINE_CODE.sub(r"<code>\1</code>", out)
    out = LINK.sub(r'<a href="\2">\1</a>', out)
    out = BOLD.sub(r"<strong>\1</strong>", out)
    return out


def table(rows: list[str]) -> str:
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head, body = cells[0], cells[2:]
    out = ["<table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"]
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</table>")
    return "".join(out)


def convert(md: str) -> str:
    blocks, buf = [], []
    lines = md.split("\n")

    def flush():
        if buf:
            text = " ".join(l.strip() for l in buf).strip()
            if text:
                blocks.append(f"<p>{inline(text)}</p>")
            buf.clear()

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("<"):
            flush()
            raw = []
            while i < len(lines) and lines[i].strip():
                raw.append(lines[i])
                i += 1
            blocks.append("\n".join(raw))
            continue
        if line.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            blocks.append(table(rows))
            continue
        if line.startswith("#"):
            flush()
            level = len(line) - len(line.lstrip("#"))
            blocks.append(f"<h{level}>{inline(line[level:].strip())}</h{level}>")
            i += 1
            continue
        if line.strip() == "---":
            flush()
            blocks.append("<hr>")
            i += 1
            continue
        if line.strip() == "":
            flush()
        else:
            buf.append(line)
        i += 1
    flush()
    return "\n".join(blocks)


CSS = """
body{margin:0;font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
.pane{width:900px;margin:0 auto;padding:32px 24px 56px;box-sizing:border-box}
.light{background:#fff;color:#1f2328}
.dark{background:#0d1117;color:#e6edf3}
img{max-width:100%;height:auto}
h2{font-size:1.5em;font-weight:600;border-bottom:1px solid;padding-bottom:.3em;margin:32px 0 16px}
.light h2{border-color:#d1d9e0}.dark h2{border-color:#3d444d}
p{line-height:1.55;margin:0 0 18px;font-size:16px}
a{color:#0969da;text-decoration:none}.dark a{color:#4493f8}
table{border-collapse:collapse;width:100%;font-size:15px;margin-bottom:18px}
td,th{border:1px solid;padding:6px 12px;text-align:left;vertical-align:top}
.light td,.light th{border-color:#d1d9e0}.dark td,.dark th{border-color:#3d444d}
th{font-weight:600;background:rgba(129,139,152,.06)}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:85%;padding:.15em .4em;border-radius:6px;background:rgba(129,139,152,.14)}
hr{border:0;border-top:1px solid;margin:24px 0}
.light hr{border-color:#d1d9e0}.dark hr{border-color:#3d444d}
sub{font-size:80%;opacity:.85}
"""


def main() -> int:
    body = convert(Path("README.md").read_text(encoding="utf-8"))
    for scheme in ("light", "dark"):
        doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="pane {scheme}">{body}</div></body></html>"""
        out = Path(f"preview-{scheme}.html")
        out.write_text(doc, encoding="utf-8")
        print(f"{out}: {len(doc)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
