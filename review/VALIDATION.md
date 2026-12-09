# Leadership Perspectives review

Implemented locally; not committed, pushed, or deployed.

## Build and content

- `python3 scripts/build_recommendations.py` — passed; generated four static recommendation cards.
- `python3 scripts/build_recommendations.py --check` — passed; generated markup matches the JSON source.
- `git diff --check` — passed.
- This repository has no production compilation step. The generated homepage is ready for the existing static GitHub Pages publishing process.
- Verified all four quotations and names against the structured source, including the nonbreaking hyphen in “product‑marketing.”
- Verified ascending display order, empty/three/five-entry rendering, HTML escaping, optional secure LinkedIn profile links, and rejection of non-HTTPS/non-LinkedIn profile destinations.
- Confirmed existing description/title metadata, navigation, portfolio, contact/footer markup and existing JavaScript remain unchanged.

## Browser and accessibility checks

Used isolated headless Google Chrome against a local HTTP preview. Raw geometry results are in `layout-validation.json`.

- Widths: 1440, 900, 768, 701, 700, 390 and 320 CSS pixels.
- No horizontal page overflow at any tested width.
- Equal heights and aligned attribution bottoms within each desktop row; one column at 700px and below.
- Recommendation order and section placement verified in the rendered DOM.
- Temporarily added a fifth card in the browser and confirmed no overflow at desktop/mobile widths.
- Full recommendations link destination, `_blank`, and `noopener noreferrer` verified. External LinkedIn availability and authentication behavior were not tested.
- Existing portfolio images load successfully.
- Semantic section heading, blockquotes, figures and figcaptions; decorative SVGs hidden from assistive technology; links retain native keyboard behavior and focus outlines.
- Text contrast on white: primary 14.97:1, secondary 5.49:1, accent/link 6.05:1. All pass WCAG AA text contrast.
- Visually inspected `leadership-desktop.png` (1440px) and `leadership-mobile.png` (390px).
- No screen-reader audit or cross-browser suite was performed.

## Implementation decisions

- Preserved the existing light-only theme; dark mode is not supported by the current site.
- Reused the existing two-column grid, 700px breakpoint, colors, spacing and border radius.
- Kept navigation unchanged to avoid clutter.
- Used the existing external-link arrow instead of adding a LinkedIn icon.
- Added a standard-library Python generator because the original site has no content collection or build system. Generated HTML is checked in, so recommendations require no client JavaScript and deployment requires no new build service or dependency.
- No substantive deviations from the specification.

## Files

- Modified: `index.html`, `README.md`, `WEBSITE_BRIEF.md`.
- Added: `data/recommendations.json`, `scripts/build_recommendations.py`.
- Added review artifacts: `review/leadership-desktop.png`, `review/leadership-mobile.png`, `review/layout-validation.json`, `review/VALIDATION.md`.
