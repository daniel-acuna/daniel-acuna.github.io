#!/usr/bin/env python3
"""Export local BibTeX and publication JSON without fetching external services."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
records=json.loads((ROOT/'_data/publications.json').read_text())
assert len({item['id'] for item in records})==len(records), 'Duplicate publication IDs'
assert len({item['slug'] for item in records})==len(records), 'Duplicate publication slugs'
for item in records:
    assert item['title'] and item['authors'] and item['bibtex'],item['id']
(ROOT/'assets/publications.bib').write_text('\n\n'.join(item['bibtex'].strip() for item in records)+'\n')
print(f'Exported {len(records)} BibTeX records.')
