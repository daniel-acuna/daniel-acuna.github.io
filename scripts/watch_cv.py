#!/usr/bin/env python3
"""Keep the local PDF and BibTeX synchronized while Jekyll serves the site."""
from pathlib import Path
import subprocess
import sys
import time
ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    ROOT / '_data/cv.json',
    ROOT / '_data/publications.json',
    ROOT / '_data/media.json',
    ROOT / 'scripts/build_cv.py',
    ROOT / 'scripts/build_bibliography.py',
    ROOT / 'scripts/build_paper_pages.py',
]
last = None
try:
    while True:
        current = tuple(p.stat().st_mtime_ns if p.exists() else None for p in SOURCES)
        if current != last:
            try:
                for script in ('build_paper_pages.py', 'build_bibliography.py', 'build_cv.py'):
                    subprocess.run([sys.executable, str(ROOT / 'scripts' / script)], check=True, cwd=ROOT)
            except subprocess.CalledProcessError:
                print('CV build failed. Watching for the next source edit.', file=sys.stderr, flush=True)
            last = current
        time.sleep(1)
except KeyboardInterrupt:
    pass
