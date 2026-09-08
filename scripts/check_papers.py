#!/usr/bin/env python3
"""Check paper discovery, citation metadata, resource events, and responsive reading."""
from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import json
import os
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BASE = os.environ.get('SITE_CHECK_URL', 'http://127.0.0.1:4000')
SHOTS = ROOT / '.impeccable/review/research'
SHOTS.mkdir(parents=True, exist_ok=True)
papers = json.loads((ROOT / '_data/publications.json').read_text())
report = {'checks': [], 'errors': []}

def check(condition, label):
    report['checks'].append({'name': label, 'passed': bool(condition)})
    if not condition:
        raise AssertionError(label)

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta' and 'name' in attrs:
            self.meta.setdefault(attrs['name'], []).append(attrs.get('content', ''))

for paper in papers:
    html = (ROOT / '_site/publications' / paper['slug'] / 'index.html').read_text()
    parsed = Metadata()
    parsed.feed(html)
    check(parsed.meta.get('citation_title') == [paper['title']], 'Title metadata: ' + paper['id'])
    check(len(parsed.meta.get('citation_author', [])) == len(paper['authors']), 'Author metadata: ' + paper['id'])
    check(all(all(values) for key, values in parsed.meta.items() if key.startswith('citation_')), 'No empty citation metadata: ' + paper['id'])
    check((ROOT / 'assets/citations' / (paper['slug'] + '.bib')).read_text().strip() == paper['bibtex'].strip(), 'BibTeX: ' + paper['id'])

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path=os.environ.get('PLAYWRIGHT_CHROMIUM_EXECUTABLE'))
    context = browser.new_context(viewport={'width': 1440, 'height': 1000}, reduced_motion='reduce', permissions=['clipboard-read', 'clipboard-write'])
    # Local verification must not pollute the live property.
    context.route('**/*googletagmanager.com/**', lambda route: route.abort())
    context.route('**/*google-analytics.com/**', lambda route: route.abort())
    context.route('**/g/collect**', lambda route: route.abort())
    page = context.new_page()
    page.on('pageerror', lambda error: report['errors'].append(str(error)))
    paper = next(pub for pub in papers if pub['id'] == 'meguimtsop2026sciintbench')
    route = '/publications/' + paper['slug'] + '/'
    page.goto(BASE + route, wait_until='networkidle')
    check(page.locator('main h1').inner_text() == paper['title'], 'Paper page title')
    check(page.locator('.paper-abstract').is_visible(), 'Abstract or overview visible')
    check(page.locator('.paper-bibtex pre').is_visible(), 'Citation visible without opening a control')
    page.evaluate("() => { window.paperEvents=[]; window.gtag=(...args)=>window.paperEvents.push(args); }")
    # Load this production-only listener explicitly when the dev server is in use.
    if page.locator('script[src="/assets/js/research-analytics.js"]').count() == 0:
        page.add_script_tag(url=BASE + '/assets/js/research-analytics.js')
    page.locator('[data-copy-citation]').click()
    check(page.evaluate('navigator.clipboard.readText()').strip() == paper['bibtex'].strip(), 'Copy puts the actual citation on the clipboard')
    events = page.evaluate('window.paperEvents')
    check(events == [['event', 'citation_copy', {'paper_id': paper['id']}]], 'One citation event after successful copy')
    page.evaluate("Object.defineProperty(navigator, 'clipboard', {value:{writeText:()=>Promise.reject(new Error('test denial'))}, configurable:true})")
    page.locator('[data-copy-citation]').click()
    check(len(page.evaluate('window.paperEvents')) == 1, 'Failed copy does not count as a citation copy')
    check('select' in page.locator('.copy-status').inner_text().lower(), 'Failed copy offers a manual fallback')
    with page.expect_download():
        page.locator('a[data-research-resource="bibtex"]').click()
    events = page.evaluate('window.paperEvents')
    check(events[-1] == ['event', 'paper_resource_click', {'paper_id': paper['id'], 'resource_type': 'bibtex'}], 'Resource click retains normal download behavior and identifies the paper')
    page.goto(BASE + '/publications/', wait_until='networkidle')
    check(page.locator('[data-publication]').count() == len(papers), 'All publications listed')
    check(page.locator('.pub-resource-links a[data-research-resource]').count() == sum(r.get('active', True) for pub in papers for r in pub.get('resources', [])), 'Every active research resource linked from the archive')
    page.locator('#pub-search').fill('SciIntBench')
    check(page.locator('[data-publication]:visible').count() == 1, 'Archive search retained')
    results = context.request.get(BASE + '/search.json').json()
    urls = [item['url'] for item in results]
    check(all(urls.count('/publications/' + pub['slug'] + '/') == 1 for pub in papers), 'Site search contains each paper exactly once')
    page.goto(BASE + '/', wait_until='networkidle')
    check(page.locator('.research-contribution').count() == 3, 'Three featured studies')
    for figure in page.locator('.research-figure img').all():
        figure.scroll_into_view_if_needed()
        figure.evaluate('(img)=>img.decode()')
    check(page.locator('.research-figure img').evaluate_all('(images)=>images.every(img=>img.complete && img.naturalWidth>0)'), 'All original figures load')
    for width in [320, 390, 768, 1440]:
        page.set_viewport_size({'width': width, 'height': 1000})
        for url in ['/', '/publications/', route, '/publications/' + papers[-1]['slug'] + '/']:
            page.goto(BASE + url, wait_until='networkidle')
            check(not page.evaluate('document.documentElement.scrollWidth>window.innerWidth+1'), f'No overflow at {width}px: {url}')
    nojs = browser.new_context(java_script_enabled=False, viewport={'width': 390, 'height': 844})
    nj = nojs.new_page()
    nj.goto(BASE + route)
    check(nj.locator('.paper-bibtex pre').is_visible(), 'Citation remains accessible without JavaScript')
    check(nj.locator('a[data-research-resource]').count() > 0, 'Resources remain accessible without JavaScript')
    check(not report['errors'], 'No JavaScript runtime errors')
    if os.environ.get('CAPTURE_RESEARCH') == '1':
        for name, width, height in [('desktop', 1440, 1000), ('mobile', 390, 844), ('user-768', 768, 816)]:
            page.set_viewport_size({'width': width, 'height': height})
            page.goto(BASE + '/', wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            for img in page.locator('img').all():
                img.scroll_into_view_if_needed()
                img.evaluate('(img)=>img.decode()')
            page.evaluate('window.scrollTo(0,0)')
            page.screenshot(path=str(SHOTS / f'{name}.png'), full_page=True)
            page.evaluate('document.activeElement.blur()')
            box = page.locator('.featured-research').bounding_box()
            with Image.open(SHOTS / f'{name}.png') as shot:
                shot.crop((round(box['x']), round(box['y']), round(box['x']+box['width']), round(box['y']+box['height']))).save(SHOTS / f'{name}-features.png')
            page.goto(BASE + route, wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            for img in page.locator('img').all():
                img.scroll_into_view_if_needed()
                img.evaluate('(img)=>img.decode()')
            page.evaluate('document.activeElement.blur(); window.scrollTo(0,0)')
            page.screenshot(path=str(SHOTS / f'{name}-paper.png'), full_page=True)
        page.goto(BASE + '/publications/', wait_until='networkidle')
        page.locator('[data-publication]').nth(1).scroll_into_view_if_needed()
        page.screenshot(path=str(SHOTS / 'archive.png'))
    browser.close()
(SHOTS / 'checks.json').write_text(json.dumps(report, indent=2))
print(json.dumps({'passed': len(report['checks']), 'errors': report['errors']}, indent=2))
