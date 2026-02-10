# Changelog

## v1.0.0 — 2026-02-09

### Features
- **Single Report Generation**: Upload GEI scorecard → full report with:
  - Composite score and tier classification
  - Domain scores with horizontal bar chart (SVG)
  - Gender equity journey path visualization
  - Executive summary with strength/weakness identification
  - Domain-by-domain narrative with strengths and recommendations
  - **Full question-by-question detail**: question text, type, all possible answers (with selected highlighted), score, thresholds, tier, and tier-specific recommendation
  - Conclusion and prioritized next steps

- **Comparison Report**: Upload baseline + progress scorecards → progress report with:
  - Hero percentage improvement display
  - Side-by-side baseline vs progress scores
  - Domain comparison chart showing baseline overlay
  - Executive summary with statistical significance assessment
  - Domain-by-domain analysis showing **every question that changed**:
    - Point delta badge (+N pts) for each change
    - Score transition (e.g., 40 → 70) and tier transitions
    - Narrative explaining what the improvement means for organizational capacity
    - Declined items with impact narrative
    - Priority areas still at Basic with actionable recommendations

- **AI-Powered Analysis** (optional): Anthropic API integration for LLM-generated comparison narrative

- **PDF Download**: html2pdf.js-based client-side PDF generation with direct download

- **Template Editor**: Customizable report section templates stored in-app

### Technical
- Standalone HTML file — no build tools, no server, no installation
- React 18 + Babel in-browser transpilation
- SheetJS for Excel/CSV parsing
- Equal Origins horizontal logo (white background, proper aspect ratio)
- Print-optimized CSS with `@media print` styles
- Dark theme UI with DM Sans / Playfair Display / JetBrains Mono typography
