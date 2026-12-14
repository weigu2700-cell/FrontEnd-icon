#!/usr/bin/env python3
"""Workbench design preview for the shipped Daylight surfaces and inks."""
from pathlib import Path
import html
import re
import sys
from generate_light_theme import P, CLAUDE, CLAUDE_NAME

ROOT = Path(__file__).resolve().parents[1]
VERSION = '1.8.8'
# `preview_daylight.py claude` renders the Claude-palette variant.
CLAUDE_MODE = sys.argv[1:] == ['claude']
if CLAUDE_MODE:
    P = CLAUDE
W, H = 1120, 560
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         '<defs><clipPath id="win"><rect width="1120" height="560" rx="12"/></clipPath>'
         '<filter id="sh" x="-10%" y="-10%" width="120%" height="140%">'
         '<feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#1F2329" flood-opacity=".10"/></filter></defs>',
         '<g clip-path="url(#win)">']

def rect(x, y, w, h, fill, rx=0, extra=''):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{P.get(fill, fill)}" {extra}/>')

def text(x, y, value, role='fg', size=13, family='-apple-system,Segoe UI,Arial', weight=400, anchor='start'):
    parts.append(f'<text x="{x}" y="{y}" fill="{P.get(role, role)}" font-family="{family}" font-size="{size}" '
                 f'font-weight="{weight}" text-anchor="{anchor}">{html.escape(value)}</text>')

def icon(name, x, y, size=16):
    """Inline a shipped explorer icon at its real 16px size."""
    body = (ROOT / 'icons' / (name + '.svg')).read_text()
    inner = body.split('viewBox="0 0 24 24">', 1)[1].rsplit('</svg>', 1)[0]
    parts.append(f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 24 24">{inner}</svg>')

# Title bar, activity bar, side bar, tabs, editor and status bar.
rect(0, 0, W, H, 'bg')
rect(0, 0, W, 38, 'chrome'); rect(0, 37, W, 1, 'line')
for i, c in enumerate(('#FF5F57', '#FEBC2E', '#28C840')):
    parts.append(f'<circle cx="{20 + i * 20}" cy="19" r="6" fill="{c}"/>')
text(W / 2, 24, 'backend — ' + (CLAUDE_NAME if CLAUDE_MODE else 'Forge Daylight'), 'muted', 12, anchor='middle')
rect(0, 38, 48, H - 64, 'chrome'); rect(47, 38, 1, H - 64, 'line')
rect(0, 50, 2, 28, 'accent')
for i in range(4):
    rect(15, 55 + i * 46, 18, 18, 'accent' if i == 0 else '#A4ABB8', 4,
         'fill-opacity="1"' if i == 0 else 'fill-opacity=".55"')
parts.append(f'<circle cx="34" cy="148" r="7" fill="{P["accent"]}"/>')
text(34, 152, '3', 'white', 9, weight=700, anchor='middle')

rect(48, 38, 232, H - 64, 'panel'); rect(279, 38, 1, H - 64, 'line')
text(64, 62, 'EXPLORER', 'muted', 11, weight=600)
rect(48, 74, 231, 22, 'chrome')
text(64, 89, '⌄  BACKEND', 'fg', 11, weight=700)
tree = [(0, 'folder-blue-open', 'app', False), (1, 'folder-services-open', 'services', False),
        (2, 'file-python-service', 'order_service.py', 'active'), (2, 'file-python-service', 'stock_service.py', False),
        (1, 'folder-router', 'routers', 'hover'), (1, 'folder-py-models', 'models', False),
        (1, 'folder-py-schemas', 'schemas', False), (0, 'folder-tests', 'tests', False),
        (0, 'file-python-project', 'pyproject.toml', False), (0, 'file-markdown', 'README.md', False),
        (0, 'file-docker', 'compose.yaml', False)]
for i, (depth, name, label, state) in enumerate(tree):
    y = 100 + i * 24
    if state == 'active':
        rect(48, y, 231, 24, 'selection')
    elif state == 'hover':
        rect(48, y, 231, 24, 'hover')
    icon(name, 70 + depth * 14, y + 4)
    text(94 + depth * 14, y + 16, label, 'fg', 13)

rect(280, 38, W - 280, 36, 'panel'); rect(280, 73, W - 280, 1, 'line')
rect(280, 38, 168, 36, 'bg'); rect(280, 38, 168, 2, 'accent')
icon('file-python-service', 294, 48); text(318, 61, 'order_service.py', 'fg', 13)
rect(448, 38, 1, 36, 'line')
icon('file-python-project', 462, 48); text(486, 61, 'pyproject.toml', 'muted', 13)
rect(600, 38, 1, 36, 'line')
text(296, 94, 'app  ›  services  ›  order_service.py  ›  read_response', 'muted', 12)

code = '''async def read_response(stream):
    parts: list[str] = []
    completed = False
    # Keep only text from the stream.
    async for event in stream:
        if event.type == "response.output_text.delta":
            parts.append(event.delta)
        elif event.type == "response.completed":
            completed = True
            print("Response complete")
    return parts, completed'''
keywords = {'async', 'def', 'for', 'in', 'if', 'elif', 'return'}
callables = {'read_response', 'append', 'print'}
types = {'list', 'str', 'True', 'False'}
members = {'type', 'delta', 'stream'}
for i, line in enumerate(code.splitlines(), 1):
    y = 128 + (i - 1) * 26
    if i == 7:
        rect(280, y - 18, W - 280, 26, 'current')
        rect(491, y - 16, 51, 21, 'selection', 3)  # selected word
        rect(542, y - 17, 1.6, 22, P['accent'])  # caret
    if 2 <= i <= 10:
        rect(341, y - 18, 1, 26, 'line')  # indent guide
    text(322, y, f'{i:>2}', 'fg' if i == 7 else '#A4ABB8', 12, 'SF Mono,Menlo,monospace', anchor='end')
    spans = []
    for token in re.findall(r'#[^\n]*|"[^"\n]*"|[A-Za-z_]\w*|\s+|.', line):
        role = ('muted' if token.startswith('#') else 'green' if token.startswith('"') else
                'keyword' if token in keywords else 'purple' if token in callables else
                'blue' if token in types else 'gray' if token in members else 'fg')
        spans.append(f'<tspan fill="{P[role]}">{html.escape(token)}</tspan>')
    parts.append(f'<text x="340" y="{y}" font-family="SF Mono,Menlo,monospace" font-size="14" '
                 f'xml:space="preserve">{"".join(spans)}</text>')
# A hover card on the floating widget surface.
parts.append('<g filter="url(#sh)">')
rect(560, 402, 356, 112, 'white', 8, f'stroke="{P["line"]}"')
parts.append('</g>')
text(576, 427, '(method) def append(object: str, /) -> None', 'fg', 12, 'SF Mono,Menlo,monospace')
rect(560, 440, 356, 1, 'line')
text(576, 462, 'Append object to the end of the list.', 'muted', 12)
rect(576, 476, 80, 24, 'accent', 5); text(616, 492, 'Go to def', 'white', 11, weight=600, anchor='middle')
rect(664, 476, 80, 24, 'chrome', 5); text(704, 492, 'Peek', 'fg', 11, anchor='middle')

rect(0, H - 26, W, 26, 'panel'); rect(0, H - 26, W, 1, 'line')
rect(0, H - 26, 30, 26, 'accent'); text(15, H - 9, '⇄', 'white', 12, anchor='middle')
text(44, H - 9, 'main', 'muted', 12)
text(W - 16, H - 9, 'Python 3.12   UTF-8   LF   Ln 7, Col 20', 'muted', 12, anchor='end')
parts.append('</g>')
parts.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="{P["line"]}"/>')
parts.append('</svg>')
(ROOT / f'previewIcon/forge-daylight{"-claude" if CLAUDE_MODE else ""}-{VERSION}.svg').write_text(''.join(parts))
