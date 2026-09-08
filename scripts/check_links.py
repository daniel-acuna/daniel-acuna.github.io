#!/usr/bin/env python3
"""Validate every same-site link/asset emitted by Jekyll, without network calls."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
import json
ROOT=Path(__file__).resolve().parents[1]/'_site'
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:self.ids.add(attrs['id'])
        for key in ('href','src'):
            if key in attrs:self.links.append(attrs[key])
errors=[];checked=0
for file in ROOT.rglob('*.html'):
    if '/docs/' in str(file):continue
    parser=Links();parser.feed(file.read_text(errors='replace'))
    for link in parser.links:
        url=urlparse(link)
        if url.scheme or url.netloc or link.startswith('data:'):continue
        if not url.path:
            if url.fragment and url.fragment not in parser.ids and url.fragment!='top':errors.append([str(file.relative_to(ROOT)),link,'missing fragment'])
            continue
        target=ROOT/unquote(url.path).lstrip('/') if url.path.startswith('/') else file.parent/unquote(url.path)
        if target.is_dir():target=target/'index.html'
        checked+=1
        if not target.exists():errors.append([str(file.relative_to(ROOT)),link,'missing file'])
print(json.dumps({'checked':checked,'errors':errors},indent=2))
raise SystemExit(bool(errors))
