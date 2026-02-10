# Architecture & Developer Guide

## Overview

The GEI App is a single-file React application that runs entirely in the browser. The source is `src/gei-app.jsx` which gets compiled by `build.py` into `dist/GEI_App.html`.

## Source Structure (gei-app.jsx)

The file is organized in this order:

### 1. Constants & Config (~lines 1-30)
- `LOGO_SRC` — Base64-encoded Equal Origins logo (JPEG)
- `DKEYS` — Domain field name prefixes for parsing scorecard columns
- `DSHORT` — Short domain names for display
- `DCOL` — Domain accent colors (hex)

### 2. Utility Functions (~lines 30-75)
- `sc(v)` — Convert raw score (0-1 float or 0-10) to 0-100 scale
- `getField(row, partial)` — Find a column value by partial key match
- `getComposite(row)` — Extract composite GEI score
- `getDomainVal(row, i)` — Extract domain score by index
- `getTier(score)` — Returns `{ tier, level }` for a 0-100 score
- `tierColor(tier)` — Returns CSS color for Basic/Intermediate/Advanced
- `deriveIntent(questionText)` — NLP-lite: extracts action verb phrase from question text for narrative generation

### 3. Question Analyzer (~lines 75-110)
`analyzeQuestions(row)` — Parses all `D{n}: S{n}: Q{n}: {field}` columns from a scorecard row. Extracts:
- Question text, type, answers+weights, selected answers, comment
- Score (converted to 0-100), level scoring thresholds
- Tier classification, tier-appropriate recommendation
- Returns array of question objects sorted by domain/section/question

### 4. Narrative Builders (~lines 110-520)
- `buildReportNarrative(row)` — Single report: builds exec summary, domain narratives, conclusion, next steps
- `buildComparison(before, after)` — Comparison report: builds point deltas, domain deltas with ALL changed questions (improved + declined), impact narratives, significance assessment

### 5. Test Data (~line 195)
- `TEST_BEFORE` / `TEST_AFTER` — Hardcoded test scorecard rows for development

### 6. SVG Icons (~lines 200-215)
- `Ic` component + `P` icon path dictionary

### 7. CSS (~lines 215-260)
- Single template literal with all styles including `@media print`
- CSS custom properties on `:root` for theming
- Font imports via Google Fonts `@import`

### 8. Visualization Components (~lines 260-400)
- `JourneyPath` — SVG path showing score position on Basic→Advanced journey (supports comparison overlay)
- `DomainChart` — Horizontal bar chart for 5 domains (supports `compareRow` prop for baseline overlay)

### 9. Report Display Components (~lines 580-880)
- `ComparisonDomainSection` — Expandable domain card showing all changed questions with point deltas and narratives
- `DomainSection` — Expandable domain card for single reports (strengths + recommendations)
- `QuestionDetailCard` — Full question detail: all answers, selected, score bar, thresholds, recommendation
- `FullAssessmentDetail` — Renders all questions grouped by domain
- `AINarrativeSection` — Anthropic API caller for AI-generated comparison narrative

### 10. Main App Component (~lines 880-end)
- State management (all `useState`)
- File upload handler (SheetJS parsing)
- View routing: `home` | `generating` | `done` | `compare` | `editor`
- PDF download via `html2pdf.js`

## Data Flow

```
Excel/CSV upload
    → SheetJS parses to JSON row
    → analyzeQuestions(row) extracts all question data
    → buildReportNarrative(row) generates narrative content
    → React renders report views
    → html2pdf.js captures to PDF on download
```

## Scorecard Column Format

The GEI scorecard export has columns like:
```
Organization Name
First Name, Last Name, Respondent Email
Survey Name, Role
GEI Composite Score                    (float 0-1)
Domain 1: Organizational Capacity      (float 0-1)
Domain 2: Gender Analysis and Strategy (float 0-1)
...
D1: S1: Q1: Question Text
D1: S1: Q1: Type                       (Multiple Select, Single Select, etc.)
D1: S1: Q1: Level Scoring              ("Basic: 0-38, Intermediate: 39-65, Advanced: 66-100")
D1: S1: Q1: Answers + weights          (newline-separated)
D1: S1: Q1: Selected answer(s)         (newline-separated)
D1: S1: Q1: Comment
D1: S1: Q1: Score                      (float 0-10)
D1: S1: Q1: Basic Recommendation
D1: S1: Q1: Intermediate Recommendation
D1: S1: Q1: Advanced Recommendation
```

## Modifying the Logo

1. Replace `assets/Equal_Origins_Logo_Horizontal.jpg`
2. Generate base64: `python3 -c "import base64; print('data:image/jpeg;base64,' + base64.b64encode(open('assets/Equal_Origins_Logo_Horizontal.jpg','rb').read()).decode())" > assets/logo_base64.txt`
3. Copy the data URI into the `LOGO_SRC` constant in `src/gei-app.jsx`
4. Run `python3 build.py`

## Adding New Question Fields

1. Add parsing in `analyzeQuestions()` — match the field name from the column pattern
2. Add display in `QuestionDetailCard` component
3. If needed in comparison, add to `buildComparison()` and `ComparisonDomainSection`

## Common Bug Fix Patterns

- **Score parsing issues**: Check `sc()` function — handles both 0-1 and 0-10 scale inputs
- **Missing columns**: `getField()` uses partial key matching — verify the scorecard column names match
- **PDF rendering**: `html2pdf.js` captures the DOM ref — elements must be visible (not `display:none`)
- **Logo distortion**: All `<img>` tags use `objectFit: "contain"` — check that `width` isn't set, only `height`
