#!/usr/bin/env python3
"""Verify continuous PDF reading, zoom, deep links, and fallbacks."""
from pathlib import Path
import json
import os
import re
import subprocess
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
BASE=os.environ.get('SITE_CHECK_URL','http://127.0.0.1:4000')
PDF_PAGES=int(re.search(r'^Pages:\s+(\d+)',subprocess.check_output(['pdfinfo',str(ROOT/'assets/pdf/daniel_acuna_CV.pdf')],text=True),re.M).group(1))
SHOTS=ROOT/'.impeccable/review/continuous-cv'
SHOTS.mkdir(parents=True,exist_ok=True)
report={'checks':[], 'errors':[]}
def check(value,label):
    report['checks'].append({'name':label,'passed':bool(value)})
    assert value,label
with sync_playwright() as p:
    installed=Path('/Users/danielacuna/Library/Caches/ms-playwright/chromium-1234/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing')
    browser=p.chromium.launch(headless=True,executable_path=os.environ.get('PLAYWRIGHT_CHROMIUM_EXECUTABLE') or (str(installed) if installed.exists() else None))
    context=browser.new_context(viewport={'width':1440,'height':1000},reduced_motion='reduce')
    context.route('**/*googletagmanager.com/**',lambda route:route.abort())
    context.route('**/g/collect**',lambda route:route.abort())
    page=context.new_page()
    page.on('pageerror',lambda error:report['errors'].append(str(error)))
    page.goto(BASE+'/cv/pdf/',wait_until='networkidle')
    page.wait_for_selector('[data-page-number="1"][data-rendered="true"]')
    count=int(page.locator('[data-page-total]').inner_text())
    check(count==PDF_PAGES,f'The complete {PDF_PAGES}-page CV is loaded')
    check(page.locator('.pdf-page').count()==count,'Every page has a continuous position in the document')
    check(page.locator('[data-pdf-next],[data-pdf-previous],#pdf-page').count()==0,'No required pagination controls')
    check(page.locator('.pdf-paper[data-rendered="true"]').count()<count,'Offscreen canvases do not delay initial reading')
    for number in range(1,count+1):
        paper=page.locator(f'[data-page-number="{number}"]')
        paper.scroll_into_view_if_needed()
        page.wait_for_selector(f'[data-page-number="{number}"][data-rendered="true"]')
        check(paper.locator('.textLayer span').count()>0,f'Page {number} renders with selectable text')
    check(page.locator('.pdf-stage').evaluate('(s)=>s.scrollHeight<=s.clientHeight+1'),'Document scrolling reveals all pages without an inner vertical scrollbar')
    page.goto(BASE+'/cv/pdf/#page=8',wait_until='networkidle')
    page.wait_for_selector('[data-page-number="8"][data-rendered="true"]')
    check(page.locator('[data-page-number="8"]').evaluate('(p)=>p.getBoundingClientRect().top>=0 && p.getBoundingClientRect().top<window.innerHeight/2'),'Existing page fragment opens the requested page')
    page.locator('#pdf-zoom').select_option('1.25')
    page.wait_for_selector('[data-page-number="8"][data-rendered="true"]')
    check(abs(page.locator('[data-page-number="8"]').evaluate('(p)=>p.getBoundingClientRect().width')-765)<1,'125% zoom uses the correct page dimensions')
    check(page.locator('[data-page-number="8"]').evaluate('(p)=>p.getBoundingClientRect().top>=0 && p.getBoundingClientRect().top<180'),'Zoom keeps the current page in view')
    page.evaluate("() => { const z=document.querySelector('#pdf-zoom'); for(const value of ['1.5','1','1.25','fit']) { z.value=value; z.dispatchEvent(new Event('change')); } }")
    page.wait_for_selector('[data-page-number="8"][data-rendered="true"]')
    check(not report['errors'],'Rapid zoom changes cancel obsolete renders cleanly')
    for name,width,height in [('desktop',1440,1000),('mobile',390,844),('user-768',768,816)]:
        page.set_viewport_size({'width':width,'height':height})
        page.goto(BASE+'/cv/pdf/',wait_until='networkidle')
        page.wait_for_selector('[data-page-number="1"][data-rendered="true"]')
        page.evaluate('document.fonts.ready')
        check(not page.evaluate('document.documentElement.scrollWidth>window.innerWidth+1'),f'Fit width has no horizontal page overflow at {width}px')
        page.evaluate('window.scrollTo(0,0)')
        page.screenshot(path=str(SHOTS/f'{name}-top.png'))
        page.locator('[data-page-number="2"]').scroll_into_view_if_needed()
        page.wait_for_selector('[data-page-number="2"][data-rendered="true"]')
        page.evaluate("() => { const p=document.querySelector('[data-page-number=\"2\"]'); window.scrollTo(0,window.scrollY+p.getBoundingClientRect().top-250); }")
        page.screenshot(path=str(SHOTS/f'{name}-boundary.png'))
        if name=='mobile':
            page.locator('#pdf-zoom').select_option('1.5')
            page.wait_for_selector('.pdf-paper[data-rendered="true"]')
            check(page.locator('.pdf-stage').evaluate('(s)=>s.scrollWidth>s.clientWidth'),'Mobile zoom allows local horizontal panning')
            check(not page.evaluate('document.documentElement.scrollWidth>window.innerWidth+1'),'Mobile zoom does not widen the website')
            page.locator('#pdf-zoom').select_option('fit')
    context.route('**/pdfjs/pdf.min.mjs',lambda route:route.abort())
    page.goto(BASE+'/cv/pdf/',wait_until='networkidle')
    page.wait_for_function("document.querySelector('.pdf-status').textContent.includes('could not load')")
    check(page.locator('[data-pdf-reader] iframe').is_visible(),'Reader failure retains the native PDF fallback')
    check(page.locator('.pdf-toolbar').is_hidden(),'Unavailable controls are hidden after a load failure')
    nojs=browser.new_context(java_script_enabled=False)
    nj=nojs.new_page();nj.goto(BASE+'/cv/pdf/')
    check(nj.locator('[data-pdf-reader] iframe').is_visible(),'No-JavaScript PDF fallback remains accessible')
    check(nj.locator('a[download][href$=".pdf"]').is_visible(),'PDF download remains available without JavaScript')
    browser.close()
(SHOTS/'checks.json').write_text(json.dumps(report,indent=2))
print(json.dumps({'passed':len(report['checks']),'errors':report['errors']},indent=2))
