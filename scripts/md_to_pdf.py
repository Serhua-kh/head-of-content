#!/usr/bin/env python3
"""
Markdown → PDF renderer for Khetan Realties deliverables.

Usage:
    python scripts/md_to_pdf.py <input.md> [output.pdf]

If output.pdf is omitted, writes next to input.md with the same basename.

When brand guidelines are finalized, update the CSS in STYLE below to match —
colors, fonts, logo, cover page.
"""

import sys
from pathlib import Path
import markdown
from weasyprint import HTML, CSS

# Mobile-readable default. Will be updated with brand guidelines when provided.
STYLE = """
@page {
    size: A4;
    margin: 18mm 16mm 18mm 16mm;
    @bottom-center {
        content: counter(page) " / " counter(pages);
        font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
        font-size: 9pt;
        color: #888;
    }
}

body {
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.55;
    color: #1a1a1a;
}

h1 {
    font-size: 24pt;
    color: #0a3d62;
    border-bottom: 2px solid #0a3d62;
    padding-bottom: 6px;
    margin-top: 0;
    margin-bottom: 14px;
    page-break-after: avoid;
}

h2 {
    font-size: 16pt;
    color: #0a3d62;
    margin-top: 22px;
    margin-bottom: 10px;
    page-break-after: avoid;
}

h3 {
    font-size: 13pt;
    color: #1e5179;
    margin-top: 16px;
    margin-bottom: 8px;
    page-break-after: avoid;
}

h4 {
    font-size: 11.5pt;
    color: #2c3e50;
    margin-top: 12px;
    margin-bottom: 6px;
    page-break-after: avoid;
}

p {
    margin: 0 0 10px 0;
}

ul, ol {
    margin: 0 0 12px 18px;
    padding: 0;
}

li {
    margin-bottom: 4px;
}

strong {
    color: #0a3d62;
    font-weight: 600;
}

code {
    font-family: "Menlo", "Monaco", "Courier New", monospace;
    font-size: 9.5pt;
    background: #f4f6f8;
    padding: 1px 5px;
    border-radius: 3px;
    color: #c0392b;
}

pre {
    background: #f4f6f8;
    padding: 10px 12px;
    border-left: 3px solid #0a3d62;
    border-radius: 3px;
    font-family: "Menlo", "Monaco", "Courier New", monospace;
    font-size: 9pt;
    overflow-x: auto;
    page-break-inside: avoid;
}

pre code {
    background: transparent;
    padding: 0;
    color: #1a1a1a;
}

blockquote {
    margin: 12px 0;
    padding: 8px 14px;
    border-left: 3px solid #0a3d62;
    background: #f4f6f8;
    font-style: italic;
    color: #2c3e50;
    page-break-inside: avoid;
}

blockquote p {
    margin: 0;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin: 12px 0;
    font-size: 9.5pt;
    page-break-inside: avoid;
}

th {
    background: #0a3d62;
    color: white;
    text-align: left;
    padding: 7px 9px;
    font-weight: 600;
    border: 1px solid #0a3d62;
}

td {
    padding: 6px 9px;
    border: 1px solid #d0d7de;
    vertical-align: top;
    word-wrap: break-word;
    overflow-wrap: break-word;
}

tr:nth-child(even) td {
    background: #f4f6f8;
}

hr {
    border: none;
    border-top: 1px solid #d0d7de;
    margin: 18px 0;
}

a {
    color: #0a3d62;
    text-decoration: none;
    border-bottom: 1px dotted #0a3d62;
}

/* Footer / cover-ish touch */
.footer-note {
    font-size: 8.5pt;
    color: #888;
    border-top: 1px solid #e0e0e0;
    padding-top: 6px;
    margin-top: 20px;
}

/* Avoid orphaned headings */
h1, h2, h3, h4, h5, h6 {
    page-break-after: avoid;
}
"""

EXTS = [
    "markdown.extensions.tables",
    "markdown.extensions.fenced_code",
    "markdown.extensions.sane_lists",
    "markdown.extensions.attr_list",
]


def convert(md_path: Path, pdf_path: Path) -> None:
    md_text = md_path.read_text(encoding="utf-8")
    html_body = markdown.markdown(md_text, extensions=EXTS)
    html_doc = f"""<!doctype html>
<html>
<head><meta charset="utf-8"><title>{md_path.stem}</title></head>
<body>
{html_body}
<div class="footer-note">
    Khetan Realties — {md_path.name} · Generated {md_path.stat().st_mtime:.0f}
</div>
</body>
</html>"""
    HTML(string=html_doc).write_pdf(str(pdf_path), stylesheets=[CSS(string=STYLE)])
    print(f"Wrote: {pdf_path}")


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python scripts/md_to_pdf.py <input.md> [output.pdf]", file=sys.stderr)
        return 1
    md_path = Path(sys.argv[1]).resolve()
    if not md_path.exists():
        print(f"Not found: {md_path}", file=sys.stderr)
        return 1
    pdf_path = Path(sys.argv[2]).resolve() if len(sys.argv) >= 3 else md_path.with_suffix(".pdf")
    convert(md_path, pdf_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
