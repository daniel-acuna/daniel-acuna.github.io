#!/usr/bin/env python3
"""Check media coverage across papers, CV formats, and the clickable PDF preview."""
from pathlib import Path
import json
import os
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
BASE=os.environ.get('SITE_CHECK_URL','http://127.0.0.1:4000')
MEDIA=json.loads((ROOT/'_data/media.json').read_text())
PUBS={p['id']:p for p in json.loads((ROOT/'_data/publications.json').read_text())}
SHOTS=ROOT/'.impeccable/review/media'
SHOTS.mkdir(parents=True,exist_ok=True)
report={'checks':[], 'errors':[]}
def check(value,label):
    report['checks'].append({'name':label,'passed':bool(value)})
    assert value,label
check(len({e['url'] for e in MEDIA})==len(MEDIA),'Coverage articles are unique')
check(all(e.get('paper_id') in PUBS for e in MEDIA if e.get('paper_id')),'Coverage is associated with real publications')
with sync_playwright() as p:
    installed=Path('/Users/danielacuna/Library/Caches/ms-playwright/chromium-1234/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing')
    browser=p.chromium.launch(headless=True,executable_path=os.environ.get('PLAYWRIGHT_CHROMIUM_EXECUTABLE') or (str(installed) if installed.exists() else None))
    context=browser.new_context(viewport={'width':1440,'height':1000},reduced_motion='reduce')
    context.route('**/*googletagmanager.com/**',lambda route:route.abort())
    context.route('**/g/collect**',lambda route:route.abort())
    page=context.new_page()
    page.on('pageerror',lambda error:report['errors'].append(str(error)))
    for paper_id in dict.fromkeys(e['paper_id'] for e in MEDIA if e.get('paper_id')):
        expected=[e['url'] for e in MEDIA if e.get('paper_id')==paper_id]
        page.goto(BASE+'/publications/'+PUBS[paper_id]['slug']+'/',wait_until='networkidle')
        actual=page.locator('.paper-media a').evaluate_all('(links)=>links.map(a=>a.href)')
        check(actual==expected,f'{paper_id}: correct media pieces are linked on the paper page')
        check(page.locator('.paper-actions a[href="#media"]').is_visible(),f'{paper_id}: media is discoverable from the paper header')
    page.goto(BASE+'/publications/meguimtsop2026sciintbench/',wait_until='networkidle')
    check(page.locator('.paper-media, .paper-actions a[href="#media"]').count()==0,'Papers without coverage have no empty or misleading media section')
    page.goto(BASE+'/publications/',wait_until='networkidle')
    expected_linked=sum(bool(e.get('paper_id')) for e in MEDIA)
    check(page.locator('.media-links a').count()==expected_linked,'Publication archive exposes every paper-specific news link')
    page.goto(BASE+'/cv/',wait_until='networkidle')
    check(page.locator('#media .media-list a').evaluate_all('(links)=>links.map(a=>a.href)')==[e['url'] for e in MEDIA],'CV media section exposes every article as a real link')
    check(page.locator('#publications .media-links a').count()==expected_linked,'CV citations link the coverage beside each paper')
    page.goto(BASE+'/cv/pdf/',wait_until='networkidle')
    page.wait_for_selector('[data-page-number="1"][data-rendered="true"]')
    annotations=page.evaluate('''async () => {
      const pdfjs=await import('/assets/js/pdfjs/pdf.min.mjs');
      const task=pdfjs.getDocument({url:'/assets/pdf/daniel_acuna_CV.pdf'});
      const pdf=await task.promise;
      const result=[];
      for(let number=1;number<=pdf.numPages;number++) {
        const p=await pdf.getPage(number);
        for(const a of await p.getAnnotations({intent:'display'})) if(a.url) result.push({page:number,url:a.url});
      }
      await task.destroy();
      return result;
    }''')
    check({e['url'] for e in MEDIA}.issubset({a['url'] for a in annotations}),'Downloaded PDF contains working URI annotations for every media article')
    target=MEDIA[0]['url']
    media_page=max(a['page'] for a in annotations if a['url']==target)
    for name,width,height in [('desktop',1440,1000),('mobile',390,844),('user-768',768,816)]:
        page.set_viewport_size({'width':width,'height':height})
        for route,selector,slug in [('/publications/zhuang2025estimating/','#media','paper'),('/cv/','#media','cv'),('/publications/?q=questionable','[data-paper-id="zhuang2025estimating"]','archive'),('/','[data-paper-id="zhuang2025estimating"]','home')]:
            page.goto(BASE+route,wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            page.locator(selector).first.evaluate('(e)=>e.scrollIntoView({block:"start",behavior:"instant"})')
            if slug=='home':
                page.locator(selector).first.locator('img').evaluate_all('(images)=>Promise.all(images.map(image=>image.decode()))')
            check(not page.evaluate('document.documentElement.scrollWidth>window.innerWidth+1'),f'{slug} media fits at {width}px')
            page.screenshot(path=str(SHOTS/f'{name}-{slug}.png'))
        page.goto(BASE+f'/cv/pdf/#page={media_page}',wait_until='networkidle')
        paper=page.locator(f'[data-page-number="{media_page}"]')
        page.wait_for_selector(f'[data-page-number="{media_page}"][data-rendered="true"]')
        link=paper.locator(f'.pdf-link-layer a[href="{target}"]').first
        link.scroll_into_view_if_needed()
        link.click(trial=True)
        link.focus()
        check(link.evaluate('(a)=>document.activeElement===a && !!a.getAttribute("aria-label")'),f'PDF news link is clickable and keyboard accessible at {width}px')
        check(link.evaluate('''a=>{const r=a.getBoundingClientRect(),p=a.closest('.pdf-paper').getBoundingClientRect(); return r.left>=p.left-1&&r.right<=p.right+1&&r.top>=p.top-1&&r.bottom<=p.bottom+1}'''),f'PDF news link aligns within its page at {width}px')
        page.screenshot(path=str(SHOTS/f'{name}-pdf.png'))
        page.locator('#pdf-zoom').select_option('1.25')
        page.wait_for_selector(f'[data-page-number="{media_page}"][data-rendered="true"]')
        paper.locator(f'.pdf-link-layer a[href="{target}"]').first.click(trial=True)
        check(True,f'PDF links survive zoom at {width}px')
    # Verify an actual link navigation without sending analytics or relying on a publisher's paywall.
    page.route(target,lambda route:route.fulfill(status=200,content_type='text/html',body='<title>News destination</title>'))
    paper.locator(f'.pdf-link-layer a[href="{target}"]').first.click()
    page.wait_for_url(target)
    check(page.title()=='News destination','PDF preview follows the original media article URL')
    check(not report['errors'],'No browser errors')
    browser.close()
(SHOTS/'checks.json').write_text(json.dumps(report,indent=2))
print(json.dumps({'passed':len(report['checks']),'errors':report['errors'],'pdf_media_page':media_page},indent=2))
