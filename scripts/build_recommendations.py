#!/usr/bin/env python3
"""Render maintained recommendation data into the checked-in static homepage."""

import argparse
import json
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- BEGIN GENERATED LEADERSHIP PERSPECTIVES -->"
END = "<!-- END GENERATED LEADERSHIP PERSPECTIVES -->"


def render_card(item):
    """Render one accessible quotation and attribution; content is always escaped."""
    name = escape(item["name"])
    url = item.get("linkedin_url")
    if url:
        parsed = urlsplit(url)
        if parsed.scheme != "https" or parsed.netloc not in ("www.linkedin.com", "linkedin.com"):
            raise ValueError("linkedin_url must be an HTTPS LinkedIn URL")
        name = f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{name}</a>'
    return f'''<figure class="recommendation">
<svg class="quote-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M10 11H4V8a4 4 0 0 1 4-4M4 11v7h6v-7ZM20 11h-6V8a4 4 0 0 1 4-4M14 11v7h6v-7Z"/></svg>
<blockquote><p>{escape(item["quotation"])}</p></blockquote>
<figcaption><strong class="recommendation-name">{name}</strong><span class="recommendation-title">{escape(item["title"])}</span><span class="recommendation-company">{escape(item["company"])}</span></figcaption>
</figure>'''


def visible_recommendations(items):
    for item in items:
        if not isinstance(item.get("visible", True), bool):
            raise ValueError("visible must be a JSON boolean: true or false")
    return [item for item in items if item.get("visible", True)]


def render_section(items):
    visible = visible_recommendations(items)
    cards = "\n".join(render_card(item) for item in sorted(visible, key=lambda item: item["order"]))
    return f'''<section id="leadership-perspectives" aria-labelledby="perspectives-heading">
<div class="section-head perspectives-head"><h2 id="perspectives-heading">Leadership Perspectives</h2><p class="hint">Perspectives from the product, engineering and sales leaders I've partnered with.</p></div>
<div class="grid recommendations">
{cards}
</div>
<p class="recommendations-link"><a href="https://www.linkedin.com/in/jaylivens/details/recommendations/" target="_blank" rel="noopener noreferrer">Read the full recommendations on LinkedIn ↗</a></p>
</section>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the homepage differs from the recommendation data")
    args = parser.parse_args()
    items = json.loads((ROOT / "data/recommendations.json").read_text(encoding="utf-8"))
    homepage = ROOT / "index.html"
    original = homepage.read_text(encoding="utf-8")
    before, rest = original.split(START)
    _, after = rest.split(END)
    rendered = before + START + "\n" + render_section(items) + "\n" + END + after
    if args.check:
        if rendered != original:
            parser.exit(1, "Recommendations are out of date. Run python3 scripts/build_recommendations.py\n")
        print("Recommendation HTML matches data.")
    else:
        homepage.write_text(rendered, encoding="utf-8")
        print(f"Rendered {len(visible_recommendations(items))} visible recommendations into index.html.")


if __name__ == "__main__":
    main()
