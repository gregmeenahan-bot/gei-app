#!/usr/bin/env python3
"""
Equal Origins GEI App - Build Script
=====================================
Converts src/gei-app.jsx into a standalone HTML file at dist/GEI_App.html.

Usage:
    python3 build.py
"""
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(SCRIPT_DIR, 'src', 'gei-app.jsx')
OUT = os.path.join(SCRIPT_DIR, 'dist', 'GEI_App.html')

os.makedirs(os.path.join(SCRIPT_DIR, 'dist'), exist_ok=True)

with open(SRC, 'r') as f:
    jsx = f.read()

lines = jsx.split('\n')
new_lines = []
for line in lines:
    if line.startswith('import { useState'):
        new_lines.append('const { useState, useRef, useCallback, useEffect, useMemo } = React;')
    elif line.startswith('import * as XLSX'):
        new_lines.append('// XLSX loaded via CDN script tag')
    elif line.startswith('export default function App'):
        new_lines.append('function App() {')
    else:
        new_lines.append(line)

jsx_code = '\n'.join(new_lines)
jsx_code += """

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(React.createElement(App));
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Equal Origins · Gender Equity Index</title>
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🌿</text></svg>">
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { background: #0a1f1c; }
    #root { min-height: 100vh; }
    #loading { display: flex; align-items: center; justify-content: center; height: 100vh; color: #4CAF78; font-family: Georgia, serif; font-size: 20px; flex-direction: column; gap: 16px; }
    #loading .spinner { width: 40px; height: 40px; border: 3px solid rgba(76,175,120,0.2); border-top-color: #4CAF78; border-radius: 50%; animation: spin 1s linear infinite; }
    @keyframes spin { to { transform: rotate(360deg); } }
  </style>
</head>
<body>
  <div id="root">
    <div id="loading">
      <div class="spinner"></div>
      <div>Loading Gender Equity Index...</div>
    </div>
  </div>
  <script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://cdn.sheetjs.com/xlsx-0.20.1/package/dist/xlsx.full.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.2/html2pdf.bundle.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
  <script type="text/babel" data-type="module">
__JSX_CODE__
  </script>
</body>
</html>"""

html = TEMPLATE.replace('__JSX_CODE__', jsx_code)

with open(OUT, 'w') as f:
    f.write(html)

size = os.path.getsize(OUT)
print(f"Built: {OUT}")
print(f"  Size: {size:,} bytes ({size/1024:.0f} KB)")
