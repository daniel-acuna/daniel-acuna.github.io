"""Verify the portrait's animation, input response, and static fallbacks."""
from pathlib import Path
import json
import os
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / '.impeccable/review'
checks = []
def check(value, label):
    checks.append({'name': label, 'passed': bool(value)})
    assert value, label

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path=os.environ.get('PLAYWRIGHT_CHROMIUM_EXECUTABLE'))
    context = browser.new_context(viewport={'width': 1440, 'height': 1000}, reduced_motion='no-preference')
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.add_init_script('''window.portraitDraws = 0;
      const draw = WebGLRenderingContext.prototype.drawArrays;
      WebGLRenderingContext.prototype.drawArrays = function(...args) {
        window.portraitDraws++; return draw.apply(this, args);
      };''')
    page.goto('http://127.0.0.1:4000/', wait_until='networkidle')
    page.wait_for_selector('.portrait-ready canvas')
    check(page.locator('.portrait-replay').is_visible(), 'Animation initialized and replay available')
    page.wait_for_timeout(2900)
    art = page.locator('.portrait-art')
    baseline = art.screenshot()
    page.screenshot(path=str(SHOTS / 'desktop-motion.png'))
    draws = page.evaluate('portraitDraws')
    page.wait_for_timeout(500)
    check(page.evaluate('portraitDraws') == draws, 'Animation stops after initial reveal')
    bounds = art.bounding_box()
    page.mouse.move(bounds['x'] + bounds['width'] * .5, bounds['y'] + bounds['height'] * .4)
    page.wait_for_timeout(80)
    changed = art.screenshot()
    page.screenshot(path=str(SHOTS / 'desktop-pointer.png'))
    check(changed != baseline and page.evaluate('portraitDraws') > draws, 'Pointer creates a visible localized ripple')
    page.mouse.move(30, 90)
    page.wait_for_timeout(1900)
    draws = page.evaluate('portraitDraws')
    page.wait_for_timeout(500)
    check(page.evaluate('portraitDraws') == draws, 'Pointer animation settles and stops')
    page.locator('.portrait-replay').click()
    page.wait_for_timeout(180)
    page.screenshot(path=str(SHOTS / 'desktop-reveal.png'))
    check(art.screenshot() != baseline, 'Replay starts a visible assembly reveal')
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_selector('.portrait-art canvas', state='detached')
    check(page.locator('.portrait-art canvas').count() == 0, 'Live reduced-motion preference removes animation')
    check(not page.locator('.portrait-replay').is_visible(), 'Reduced-motion control remains hidden')
    check(page.locator('.portrait-art img').evaluate('(img)=>getComputedStyle(img).opacity') == '1', 'Accessible static portrait remains visible')
    page.emulate_media(reduced_motion='no-preference')
    page.wait_for_selector('.portrait-ready canvas')
    page.evaluate("document.querySelector('.portrait-art canvas').getContext('webgl').getExtension('WEBGL_lose_context').loseContext()")
    page.wait_for_timeout(100)
    check(page.locator('.portrait-art canvas').count() == 0, 'WebGL context loss restores the image fallback')
    check(not errors, 'No portrait JavaScript errors')
    context.close()
    mobile = browser.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, reduced_motion='no-preference')
    page = mobile.new_page()
    page.goto('http://127.0.0.1:4000/', wait_until='networkidle')
    page.wait_for_selector('.portrait-ready canvas')
    page.wait_for_timeout(2700)
    page.screenshot(path=str(SHOTS / 'mobile-motion.png'), full_page=True)
    page.locator('.portrait-replay').tap()
    check(page.locator('.portrait-ready canvas').count() == 1, 'Touch replay operates without scroll interception')
    mobile.close()
    browser.close()

result = {'checks': checks, 'errors': errors}
(SHOTS / 'portrait-checks.json').write_text(json.dumps(result, indent=2))
print(json.dumps({'passed': len(checks), 'errors': errors}))
