import sys,glob,os
from playwright.sync_api import sync_playwright
fs=sys.argv[1:] or sorted(glob.glob('fr_*.html'))
B=next(b for b in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") if os.path.exists(b))
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=B,args=['--allow-file-access-from-files'])
    pg=br.new_page(viewport={'width':1920,'height':1080})
    for f in fs:
        pg.goto('file:///'+os.path.abspath(f).replace('\\','/'));pg.wait_for_load_state('networkidle');pg.evaluate('document.fonts.ready')
        pg.screenshot(path=f[:-5]+'.png',omit_background=True)
    br.close()
print('done',len(fs))
