"""CueShift integration tests by vbqu."""
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright


def output(page):
    with page.expect_download() as save:
        page.click('#save')
    return save.value.path().read_text(encoding='utf-8')


def run():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        page = browser.new_page(viewport={'width':1360,'height':940})
        page.set_default_timeout(5000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        page.context.set_offline(True)
        assert 'sunset' in page.inner_text('#caption')
        page.click('#linear')
        page.fill('#tb','00:00:14.200')
        page.screenshot(path='preview.png',full_page=True)
        srt = output(page)
        assert '00:00:05,400 --> 00:00:08,150' in srt
        assert '00:00:14,200 --> 00:00:16,400' in srt
        page.fill('#tb','00:00:00.000')
        assert page.is_disabled('#save')
        page.click('#fixed')
        page.fill('#offset','-5500')
        assert '1 omitted' in page.inner_text('#notice')
        assert output(page).startswith('1\n00:00:00,000 --> 00:00:02,000')
        data='\ufeff1\r\n00:00:00,010 --> 00:00:02,000\r\nŽluťoučký\r\nkoník'
        page.set_input_files('#file',{'name':'cz.srt','mimeType':'text/plain','buffer':data.encode()})
        page.get_by_text('cz.srt',exact=True).wait_for()
        assert page.is_disabled('#linear')
        page.click('#plus')
        page.select_option('#format','VTT')
        text=output(page)
        assert text.startswith('WEBVTT\n\n1\n00:00:00.110 --> 00:00:02.100')
        assert 'Žluťoučký\nkoník' in text
        if shutil.which('ffmpeg'):
            with tempfile.TemporaryDirectory() as tmp:
                clip=Path(tmp)/'test.webm'
                subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i',
                                'color=blue:s=320x180:d=3','-c:v','libvpx',str(clip)],check=True)
                page.set_input_files('#media',clip)
                page.wait_for_selector('video:visible')
                page.click('#play')
                page.get_by_text('Žluťoučký',exact=False).and_(page.locator('#caption')).wait_for(state='visible')
                page.click('#play')
                assert 'Žluťoučký' in page.inner_text('#caption')
        page.set_viewport_size({'width':375,'height':812})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    run()
    print('CueShift tests passed.')
