#!/usr/bin/env python3
"""Behavior checks and one batched capture of the finished desktop/mobile site."""
from pathlib import Path
import json
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
BASE='http://127.0.0.1:4000'
SHOTS=ROOT/'.impeccable/review'
SHOTS.mkdir(parents=True,exist_ok=True)
expected=len(json.loads((ROOT/'_data/publications.json').read_text()))
report={'checks':[], 'console_errors':[], 'overflows':[]}
def check(condition,label):
    report['checks'].append({'name':label,'passed':bool(condition)})
    if not condition: raise AssertionError(label)
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True, executable_path=os.environ.get('PLAYWRIGHT_CHROMIUM_EXECUTABLE'))
    context=browser.new_context(viewport={'width':1440,'height':1000},device_scale_factor=1,reduced_motion='reduce')
    page=context.new_page()
    page.on('pageerror',lambda error:report['console_errors'].append(str(error)))
    for route in ['/','/research/','/publications/','/cv/','/cv/pdf/','/teaching/','/funding/','/blog/','/search/']:
        response=page.goto(BASE+route,wait_until='networkidle')
        check(response.status==200,'HTTP 200 '+route)
        check(page.locator('main h1').count()==1,'One main heading '+route)
        check(page.locator('.site-header').count()==1,'Shared design '+route)
    page.goto(BASE+'/teaching/',wait_until='networkidle')
    check('Fall 2026' in page.locator('#fall-2026').inner_text(),'Fall 2026 Machine Learning is listed')
    check(page.locator('.online-course-list a').count()==3,'All three Coursera courses are linked')
    page.goto(BASE+'/cv/',wait_until='networkidle')
    check('Coursera' in page.locator('#teaching').inner_text(),'Teaching is included in the local CV')
    pdf=context.request.get(BASE+'/assets/pdf/daniel_acuna_CV.pdf')
    check(pdf.status==200 and pdf.body()[:4]==b'%PDF','Local CV PDF resolves')
    page.goto(BASE+'/cv/pdf/',wait_until='networkidle')
    check('/assets/pdf/daniel_acuna_CV.pdf' in page.locator('[data-pdf-reader]').get_attribute('data-pdf-reader'),'PDF reader uses local file')
    page.wait_for_selector('.pdf-paper[data-rendered="true"]')
    pdf_pages=int(page.locator('[data-page-total]').inner_text())
    check(page.locator('.pdf-paper').count()==pdf_pages,'All PDF pages are stacked in the document')
    check(page.locator('[data-pdf-next],[data-pdf-previous]').count()==0,'Continuous PDF does not require next/previous controls')
    check(page.locator('.pdf-paper canvas').first.evaluate('(c)=>c.width>0 && c.height>0'),'PDF canvas renders')
    check(page.locator('.textLayer span').count()>0,'PDF text layer renders')
    page.locator('[data-page-number="2"]').scroll_into_view_if_needed()
    page.wait_for_selector('[data-page-number="2"][data-rendered="true"]')
    check(page.locator('[data-page-number="1"]').count()==1,'Scrolling to page two retains page one')
    check(page.locator('.pdf-stage').evaluate('(s)=>s.scrollHeight<=s.clientHeight+1'),'PDF scrolls with the document instead of a fixed-height panel')
    page.locator('#pdf-zoom').select_option('1.25')
    page.wait_for_selector('.pdf-paper[data-rendered="true"]')
    check(abs(page.locator('.pdf-paper').first.evaluate('(p)=>parseFloat(p.style.width)')-765)<1,'PDF zoom updates stacked page sizes')
    page.goto(BASE+'/publications/',wait_until='networkidle')
    check(page.locator('[data-publication]').count()==expected,'All publication records rendered')
    page.locator('#pub-search').fill('SciIntBench')
    check(page.locator('[data-publication]:visible').count()==1,'Title search')
    page.locator('.filter-reset').click()
    page.locator('#pub-year').select_option('2026')
    check(page.locator('[data-publication]:visible').count()==7,'2026 filter has seven records')
    page.locator('#pub-format').select_option('preprint')
    check(page.locator('[data-publication]:visible').count()==4,'2026 preprints are separate')
    page.locator('#pub-search').fill('no-such-publication-xyz')
    check(page.locator('.empty-state').is_visible(),'Empty state')
    page.locator('[data-reset-filters]').click()
    check(page.locator('[data-publication]:visible').count()==expected,'Reset filters')
    page.goto(BASE+'/publications/?topic=integrity&year=2026',wait_until='networkidle')
    check(page.locator('[data-publication]:visible').count()==3,'Shareable topic/year filters')
    page.goto(BASE+'/',wait_until='networkidle')
    page.locator('[data-topic=discovery]').click()
    check(page.locator('[data-topic-panel=discovery]').is_visible(),'Research topic interaction')
    check(not page.locator('[data-topic-panel=integrity]').is_visible(),'Inactive topic is hidden')
    page.goto(BASE+'/search/',wait_until='networkidle')
    page.locator('#site-search').fill('science')
    check(page.locator('.search-result').count()>0,'Site search returns results')
    check(not report['console_errors'],'No JavaScript runtime errors')
    # Desktop and mobile are captured together in the single initial review batch.
    for name,width,height in [('desktop',1440,1000),('mobile',390,844)]:
        page.set_viewport_size({'width':width,'height':height})
        for route,slug in [('/','home'),('/publications/','publications'),('/cv/','cv'),('/cv/pdf/','pdf'),('/research/','research'),('/teaching/','teaching'),('/funding/','funding')]:
            page.goto(BASE+route,wait_until='networkidle');page.evaluate('document.fonts.ready');page.evaluate('window.scrollTo(0,0)')
            if slug=='pdf':page.wait_for_selector('.pdf-paper[data-rendered="true"]')
            overflow=page.evaluate('document.documentElement.scrollWidth>window.innerWidth+1')
            if overflow:report['overflows'].append({'route':route,'viewport':name})
            target=SHOTS/(f'{name}.png' if slug=='home' else f'{name}-{slug}.png')
            page.screenshot(path=str(target),full_page=(slug not in ['cv','publications','pdf']))
            if slug=='home':page.screenshot(path=str(SHOTS/f'{name}-hero.png'))
        if name=='mobile':
            page.goto(BASE+'/',wait_until='networkidle');page.locator('.menu-toggle').click()
            check(page.locator('#main-nav').is_visible(),'Mobile navigation opens')
            page.keyboard.press('Escape');check(not page.locator('#main-nav').is_visible(),'Escape closes mobile navigation')
    # Narrowest practical viewport and no-JS fallback, no extra screenshot pass.
    page.set_viewport_size({'width':320,'height':760})
    for route in ['/','/publications/','/cv/','/funding/']:
        page.goto(BASE+route,wait_until='networkidle')
        check(not page.evaluate('document.documentElement.scrollWidth>window.innerWidth+1'),'No 320px overflow '+route)
    nojs=browser.new_context(java_script_enabled=False,viewport={'width':390,'height':844})
    nj=nojs.new_page();nj.goto(BASE+'/publications/')
    check(nj.locator('[data-publication]').count()==expected,'Publications available without JavaScript')
    nj.goto(BASE+'/cv/');check(nj.locator('.cv-citation').count()==expected,'CV available without JavaScript')
    check(not report['overflows'],'No desktop/mobile overflow')
    browser.close()
(SHOTS/'behavior-checks.json').write_text(json.dumps(report,indent=2))
print(json.dumps({'passed':len(report['checks']),'errors':report['console_errors'],'overflows':report['overflows']},indent=2))
