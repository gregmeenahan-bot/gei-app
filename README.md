# Equal Origins — Gender Equity Index (GEI) App

A standalone browser application for generating Gender Equity Index reports from Equal Origins GEI scorecard exports.

## What It Does

- **Single Report**: Upload a GEI scorecard (.xlsx or .csv) → generates a full report with composite score, domain scores, journey visualization, executive summary, and **complete question-by-question detail** (all answers, selected answers, scores, thresholds, tier, recommendations).
- **Comparison Report**: Upload a baseline + progress scorecard → generates a progress report showing every question that changed, the point delta, tier transitions, and a narrative explaining what each improvement means for organizational capacity.
- **PDF Download**: One-click PDF generation that downloads directly to the user's machine.
- **AI-Powered Analysis** (optional): Paste an Anthropic API key in the comparison view to generate an LLM-written narrative analyzing the changes.
- **Template Editor**: Customize report section templates for different report types.

## Quick Start

1. Double-click `dist/GEI_App.html` in any browser
2. Upload a GEI scorecard export
3. Generate your report

**Requirements**: A modern browser (Chrome, Edge, Firefox, Safari) and internet access (loads React, SheetJS, and fonts from CDNs on first load).

## Project Structure

```
gei-app/
├── src/
│   └── gei-app.jsx          # Main application source (React/JSX)
├── assets/
│   ├── Equal_Origins_Logo_Horizontal.jpg   # Logo source file
│   └── logo_base64.txt       # Logo as base64 data URI
├── dist/
│   └── GEI_App.html          # Built standalone HTML (distributable)
├── docs/
│   └── ARCHITECTURE.md        # Technical architecture & conventions
├── build.py                   # Build script (JSX → standalone HTML)
├── CHANGELOG.md               # Version history
└── README.md                  # This file
```

## Development Workflow

### Making Changes

1. Edit `src/gei-app.jsx` (the single source of truth)
2. Run `python3 build.py` to rebuild `dist/GEI_App.html`
3. Open `dist/GEI_App.html` in a browser to test
4. Commit both `src/gei-app.jsx` and `dist/GEI_App.html`

### Build

```bash
python3 build.py
```

This converts the JSX source into a self-contained HTML file by:
- Replacing ES module imports with browser globals (React, XLSX)
- Wrapping the code in a Babel `<script type="text/babel">` block
- Embedding everything in a single HTML file with CDN script tags

### CDN Dependencies (loaded at runtime)

| Library | Version | Purpose |
|---------|---------|---------|
| React | 18.x | UI framework |
| ReactDOM | 18.x | DOM rendering |
| SheetJS (XLSX) | 0.20.1 | Excel/CSV file parsing |
| html2pdf.js | 0.10.2 | Client-side PDF generation |
| Babel Standalone | latest | JSX transpilation in browser |
| Google Fonts | — | DM Sans, Playfair Display, JetBrains Mono |

### Key Conventions

- **All state is client-side** — no data ever leaves the user's machine
- **Logo is embedded as base64** in the JSX source (see `LOGO_SRC` constant)
- **Scores are 0–100 scale** (raw GEI scores × 10, rounded)
- **Tiers**: Basic (0–38), Intermediate (39–65), Advanced (66–100)
- **5 Domains**: Organizational Capacity, Gender Analysis & Strategy, Reach Women, Benefit Women, Empower & Transform
- **Domain colors**: `#5BB8A6`, `#4CAF78`, `#E8A838`, `#D4764E`, `#8B6DB0`

## Distributing

Send `dist/GEI_App.html` to anyone. They double-click it, it opens in their browser, done. No installation needed.

## AI Narrative (Comparison Reports)

The comparison view has an optional Anthropic API key field. When provided, the app calls Claude Sonnet to generate a professional narrative analyzing what changed between assessments. The API key is never stored — it's only held in memory for the session.

## License

Proprietary — Equal Origins
