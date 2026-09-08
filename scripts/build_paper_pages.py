#!/usr/bin/env python3
"""Generate ordinary Jekyll pages and per-paper BibTeX for GitHub Pages safe mode."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
records = json.loads((ROOT / '_data/publications.json').read_text())
pages = ROOT / '_pages/papers'
citations = ROOT / 'assets/citations'
pages.mkdir(parents=True, exist_ok=True)
citations.mkdir(parents=True, exist_ok=True)
for paper in records:
    slug = paper['slug']
    assert re.fullmatch(r'[a-z0-9-]+', slug), slug
    # These small checked-in wrappers require no unsupported Jekyll plugins.
    frontmatter = {
        'layout': 'paper',
        'permalink': f'/publications/{slug}/',
        'title': paper['title'],
        'paper_id': paper['id'],
        'description': paper.get('summary') or f"{paper['title']} — {paper['authors_text']}. {paper['citation_venue']} ({paper['year']}).",
    }
    text = '---\n' + '\n'.join(f'{k}: {json.dumps(v, ensure_ascii=False)}' for k, v in frontmatter.items()) + '\n---\n'
    path = pages / f'{slug}.html'
    if not path.exists() or path.read_text() != text:
        path.write_text(text)
    path = citations / f'{slug}.bib'
    text = paper['bibtex'].strip() + '\n'
    if not path.exists() or path.read_text() != text:
        path.write_text(text)
print(f'Generated {len(records)} paper pages and individual BibTeX files.')
