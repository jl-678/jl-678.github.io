# jl-678.github.io

Jay Livens's static personal website. GitHub Pages serves the checked-in `index.html` and assets directly; there is no package installation or production compilation step.

## Maintain Leadership Perspectives

Edit `data/recommendations.json`. Each entry supports:

- `name`, `title`, `company`, `quotation`: displayed text; preserve approved quotation wording.
- `linkedin_url`: optional HTTPS LinkedIn profile URL, or `null` for an unlinked name.
- `order`: numeric display order, lowest first. Use distinct values for a clear order.
- `visible`: `true` to display the recommendation, or `false` to omit it from the generated homepage while keeping it in this file. Use JSON booleans without quotes. If omitted, it defaults to `true`.

Add, remove, or hide entries as needed; the grid supports any number of recommendations. After changing content or visibility, run from the repository root:

```sh
python3 scripts/build_recommendations.py
python3 scripts/build_recommendations.py --check
```

The generator uses only Python's standard library. It escapes content, validates optional LinkedIn URLs, and updates only the marked section in `index.html`. Edit the script's rendering functions to change the section markup; edit the existing inline stylesheet for presentation. Do not edit generated recommendation HTML directly.

Preview locally with `python3 -m http.server 8765`, then open `http://localhost:8765/`. Review the section at desktop and mobile widths. Commit the updated JSON and generated HTML together after review. Pushing the repository's publishing branch triggers the existing GitHub Pages deployment; wait for Jay's approval before publishing.

Review screenshots and validation notes are in `review/`.
