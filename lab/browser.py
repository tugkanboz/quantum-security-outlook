"""Exercise the static files offline in desktop and phone layouts."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    for width in (390,1280):
        page = browser.new_page(viewport={'width':width,'height':900})
        errors=[]
        page.on('pageerror',lambda exc: errors.append(str(exc)))
        page.goto((Path(__file__).resolve().parents[1]/'docs/index.html').as_uri())
        assert page.locator('#cards article').count()==10
        assert page.locator('#value').inner_text()=='4 yr shortfall'
        page.select_option('#alg',index=2)
        assert page.locator('#life').is_disabled()
        page.select_option('#sector',label='Healthcare')
        assert 'imaging' in page.locator('#action').inner_text()
        page.fill('#duration','-1')
        assert page.locator('#save').is_disabled()
        page.click('button[type=reset]')
        page.wait_for_selector('#cards article')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        with page.expect_download() as download:
            page.click('#save')
        assert download.value.suggested_filename=='scenario.json'
        assert not errors, errors
        page.close()
    browser.close()
