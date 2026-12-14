#!/usr/bin/env python3
"""Build the cheat sheet: src/cheatsheet.src.html -> cheatsheet.html (paginated, static) -> PDF.

Usage:  python3 cheat-sheet/build.py
Needs:  chromium (headless). Fonts: Liberation/Nimbus Sans Narrow, Liberation Mono.
The source's own script packs the content into A4 pages of 3 columns; this script captures the
resulting DOM, checks for overflowing pages, and prints the PDF.
"""
import pathlib, re, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
src = here / 'src' / 'cheatsheet.src.html'
out_html = here / 'cheatsheet.html'
out_pdf = here / 'CS-473 Final Cheatsheet.pdf'

dom = subprocess.run(['chromium', '--headless', '--disable-gpu', '--virtual-time-budget=8000',
                      '--dump-dom', src.as_uri()], capture_output=True, text=True, check=True).stdout
m = re.search(r'data-check="([^"]*)"', dom)
if not m:
    sys.exit('pagination script did not run')
out_html.write_text('<!doctype html>\n' + dom)
subprocess.run(['chromium', '--headless', '--disable-gpu', '--no-pdf-header-footer',
                f'--print-to-pdf={out_pdf}', out_html.as_uri()], capture_output=True, check=True)
print('check:', m.group(1))
print('wrote', out_html.name, 'and', out_pdf.name)
if 'over=none' not in m.group(1):
    sys.exit('some page overflows (a single block taller than a column?)')
